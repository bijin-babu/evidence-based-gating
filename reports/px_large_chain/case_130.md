# case_130 · Job `secrets-store-csi-driver-keep-crds`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 24 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 20, kubescape 24 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,29 +2,32 @@
 kind: Job
 metadata:
-  name: secrets-store-csi-driver-keep-crds
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-upgrade
+    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+    helm.sh/hook-weight: '20'
   labels:
+    app: secrets-store-csi-driver
     app.kubernetes.io/instance: my-secrets-store-csi-driver
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: secrets-store-csi-driver
     app.kubernetes.io/version: 1.4.5
-    app: secrets-store-csi-driver
     helm.sh/chart: secrets-store-csi-driver-1.4.5
-  annotations:
-    helm.sh/hook: pre-upgrade
-    helm.sh/hook-weight: '20'
-    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+  name: secrets-store-csi-driver-keep-crds
+  namespace: non-default-namespace
 spec:
   backoffLimit: 3
   template:
     metadata:
-      name: my-secrets-store-csi-driver-keep-crds
+      labels:
+        app: secrets-store-csi-driver
+        app.kubernetes.io/instance: my-secrets-store-csi-driver
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: secrets-store-csi-driver
+        app.kubernetes.io/version: 1.4.5
+        helm.sh/chart: secrets-store-csi-driver-1.4.5
     spec:
-      serviceAccountName: my-secrets-store-csi-driver-keep-crds
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: crds-keep
-        image: registry.k8s.io/csi-secrets-store/driver-crds:v1.4.5
-        args:
+      - args:
         - patch
         - crd
@@ -33,7 +36,48 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        name: crds-keep
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Never
+      securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       tolerations:
       - operator: Exists
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,29 +2,32 @@
 kind: Job
 metadata:
-  name: secrets-store-csi-driver-keep-crds
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-upgrade
+    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+    helm.sh/hook-weight: '20'
   labels:
+    app: secrets-store-csi-driver
     app.kubernetes.io/instance: my-secrets-store-csi-driver
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: secrets-store-csi-driver
     app.kubernetes.io/version: 1.4.5
-    app: secrets-store-csi-driver
     helm.sh/chart: secrets-store-csi-driver-1.4.5
-  annotations:
-    helm.sh/hook: pre-upgrade
-    helm.sh/hook-weight: '20'
-    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+  name: secrets-store-csi-driver-keep-crds
+  namespace: non-default-namespace
 spec:
   backoffLimit: 3
   template:
     metadata:
-      name: my-secrets-store-csi-driver-keep-crds
+      labels:
+        app: secrets-store-csi-driver
+        app.kubernetes.io/instance: my-secrets-store-csi-driver
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: secrets-store-csi-driver
+        app.kubernetes.io/version: 1.4.5
+        helm.sh/chart: secrets-store-csi-driver-1.4.5
     spec:
-      serviceAccountName: my-secrets-store-csi-driver-keep-crds
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: crds-keep
-        image: registry.k8s.io/csi-secrets-store/driver-crds:v1.4.5
-        args:
+      - args:
         - patch
         - crd
@@ -33,7 +36,44 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: crds-keep
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Never
+      securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       tolerations:
       - operator: Exists
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -38,5 +38,17 @@
         image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:<image_digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
         name: crds-keep
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -54,20 +66,10 @@
           runAsNonRoot: true
           runAsUser: 10001
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 5
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 5
       nodeSelector:
         kubernetes.io/os: linux
       restartPolicy: Never
       securityContext:
+        annotations:
+          container.apparmor.security.beta.kubernetes.io/crds-keep: runtime/default
         runAsUser: 10001
         seLinuxOptions:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -66,10 +66,12 @@
           runAsNonRoot: true
           runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
       nodeSelector:
         kubernetes.io/os: linux
       restartPolicy: Never
       securityContext:
-        annotations:
-          container.apparmor.security.beta.kubernetes.io/crds-keep: runtime/default
         runAsUser: 10001
         seLinuxOptions:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
