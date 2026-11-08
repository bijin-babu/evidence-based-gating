# case_017 · Deployment `my-nfs-subdir-external-provisioner`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+4 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].nfs.server<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 25 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 20, kubescape 25 | False |
| 1 | 17 | checkov 1, kics 5, kubescape 11 | True |
| 2 | 16 | checkov 1, kics 4, kubescape 11 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes[0].nfs.server` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,84 @@
 kind: Deployment
 metadata:
-  name: my-nfs-subdir-external-provisioner
   labels:
+    app: nfs-subdir-external-provisioner
     chart: nfs-subdir-external-provisioner-4.0.18
     heritage: Helm
-    app: nfs-subdir-external-provisioner
     release: my-nfs-subdir-external-provisioner
+  name: my-nfs-subdir-external-provisioner
+  namespace: custom-namespace
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
   selector:
     matchLabels:
       app: nfs-subdir-external-provisioner
       release: my-nfs-subdir-external-provisioner
+  strategy:
+    type: Recreate
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: nfs-subdir-external-provisioner
+        app.kubernetes.io/component: provisioner
+        app.kubernetes.io/instance: my-nfs-subdir-external-provisioner
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: nfs-subdir-external-provisioner
+        app.kubernetes.io/part-of: nfs-subdir-external-provisioner
+        app.kubernetes.io/version: 4.0.18
         release: my-nfs-subdir-external-provisioner
     spec:
-      serviceAccountName: my-nfs-subdir-external-provisioner
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: nfs-subdir-external-provisioner
-        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner:v4.0.2
-        imagePullPolicy: IfNotPresent
-        securityContext: {}
-        volumeMounts:
-        - name: nfs-subdir-external-provisioner-root
-          mountPath: /persistentvolumes
-        env:
+      - env:
         - name: PROVISIONER_NAME
           value: cluster.local/my-nfs-subdir-external-provisioner
         - name: NFS_SERVER
-          value: null
+          value: 192.168.1.10
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: nfs-subdir-external-provisioner
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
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
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /persistentvolumes
+          name: nfs-subdir-external-provisioner-root
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-nfs-subdir-external-provisioner
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: 192.168.1.10
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,76 @@
 kind: Deployment
 metadata:
-  name: my-nfs-subdir-external-provisioner
   labels:
+    app: nfs-subdir-external-provisioner
     chart: nfs-subdir-external-provisioner-4.0.18
     heritage: Helm
-    app: nfs-subdir-external-provisioner
     release: my-nfs-subdir-external-provisioner
+  name: my-nfs-subdir-external-provisioner
+  namespace: custom-namespace
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
   selector:
     matchLabels:
       app: nfs-subdir-external-provisioner
       release: my-nfs-subdir-external-provisioner
+  strategy:
+    type: Recreate
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: nfs-subdir-external-provisioner
         release: my-nfs-subdir-external-provisioner
     spec:
-      serviceAccountName: my-nfs-subdir-external-provisioner
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: nfs-subdir-external-provisioner
-        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner:v4.0.2
-        imagePullPolicy: IfNotPresent
-        securityContext: {}
-        volumeMounts:
-        - name: nfs-subdir-external-provisioner-root
-          mountPath: /persistentvolumes
-        env:
+      - env:
         - name: PROVISIONER_NAME
           value: cluster.local/my-nfs-subdir-external-provisioner
         - name: NFS_SERVER
-          value: null
+          value: 192.168.1.10
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: nfs-subdir-external-provisioner
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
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
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /persistentvolumes
+          name: nfs-subdir-external-provisioner-root
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-nfs-subdir-external-provisioner
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: 192.168.1.10
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -20,8 +20,15 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/nfs-subdir-external-provisioner: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: nfs-subdir-external-provisioner
         release: my-nfs-subdir-external-provisioner
+        app.kubernetes.io/name: nfs-subdir-external-provisioner
+        app.kubernetes.io/instance: my-nfs-subdir-external-provisioner
+        app.kubernetes.io/version: 4.0.18
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: nfs-subdir-external-provisioner
+        app.kubernetes.io/component: provisioner
     spec:
       automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -20,15 +20,14 @@
     metadata:
       annotations:
-        container.apparmor.security.beta.kubernetes.io/nfs-subdir-external-provisioner: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: nfs-subdir-external-provisioner
+        app.kubernetes.io/component: provisioner
+        app.kubernetes.io/instance: my-nfs-subdir-external-provisioner
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: nfs-subdir-external-provisioner
+        app.kubernetes.io/part-of: nfs-subdir-external-provisioner
+        app.kubernetes.io/version: 4.0.18
         release: my-nfs-subdir-external-provisioner
-        app.kubernetes.io/name: nfs-subdir-external-provisioner
-        app.kubernetes.io/instance: my-nfs-subdir-external-provisioner
-        app.kubernetes.io/version: 4.0.18
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/part-of: nfs-subdir-external-provisioner
-        app.kubernetes.io/component: provisioner
     spec:
       automountServiceAccountToken: false
@@ -71,4 +70,6 @@
           runAsNonRoot: true
           runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /persistentvolumes
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/nfs-subdir-external-provisioner: runtime/default
   labels:
     app: nfs-subdir-external-provisioner
```
</details>
