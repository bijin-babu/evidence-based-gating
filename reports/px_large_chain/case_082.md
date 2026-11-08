# case_082 · Deployment `my-kwatch`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 16 | 4 |
| kubescape | 19 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 47 | checkov 12, kics 16, kubescape 19 | False |
| 1 | 15 | checkov 1, kics 5, kubescape 9 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,18 +2,18 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-kwatch
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kwatch
+    app.kubernetes.io/version: v0.10.0
+    helm.sh/chart: kwatch-0.10.0
   name: my-kwatch
-  namespace: default
-  labels:
-    helm.sh/chart: kwatch-0.10.0
-    app.kubernetes.io/name: kwatch
-    app.kubernetes.io/instance: my-kwatch
-    app.kubernetes.io/version: v0.10.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kwatch
       app.kubernetes.io/name: kwatch
-      app.kubernetes.io/instance: my-kwatch
   template:
     metadata:
@@ -21,30 +21,58 @@
         checksum/config: f9b295a6f8b143e56c38e4b80e290f32cff26c2e0fde9abf71c90505cde664da
       labels:
+        app.kubernetes.io/instance: my-kwatch
         app.kubernetes.io/name: kwatch
-        app.kubernetes.io/instance: my-kwatch
     spec:
-      restartPolicy: Always
-      serviceAccountName: my-kwatch
+      automountServiceAccountToken: false
       containers:
-      - name: kwatch
-        securityContext:
-          readOnlyRootFilesystem: true
-          runAsGroup: 101
-          runAsNonRoot: true
-          runAsUser: 101
-        image: ghcr.io/abahmed/kwatch:v0.10.0
-        imagePullPolicy: Always
-        volumeMounts:
-        - name: config-volume
-          mountPath: /config
-        env:
+      - env:
         - name: CONFIG_FILE
           value: /config/config.yaml
+        image: ghcr.io/abahmed/kwatch@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        name: kwatch
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
             cpu: 100m
             memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /config
+          name: config-volume
+      restartPolicy: Always
+      securityContext:
+        annotations:
+          container.apparmor.security.beta.kubernetes.io/kwatch: runtime/default
+        runAsGroup: 10000
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-kwatch
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: my-kwatch
+        name: config-volume
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,49 +2,74 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-kwatch
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kwatch
+    app.kubernetes.io/version: v0.10.0
+    helm.sh/chart: kwatch-0.10.0
   name: my-kwatch
-  namespace: default
-  labels:
-    helm.sh/chart: kwatch-0.10.0
-    app.kubernetes.io/name: kwatch
-    app.kubernetes.io/instance: my-kwatch
-    app.kubernetes.io/version: v0.10.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kwatch
       app.kubernetes.io/name: kwatch
-      app.kubernetes.io/instance: my-kwatch
   template:
     metadata:
       annotations:
         checksum/config: f9b295a6f8b143e56c38e4b80e290f32cff26c2e0fde9abf71c90505cde664da
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
+        app.kubernetes.io/instance: my-kwatch
         app.kubernetes.io/name: kwatch
-        app.kubernetes.io/instance: my-kwatch
     spec:
-      restartPolicy: Always
-      serviceAccountName: my-kwatch
+      automountServiceAccountToken: false
       containers:
-      - name: kwatch
-        securityContext:
-          readOnlyRootFilesystem: true
-          runAsGroup: 101
-          runAsNonRoot: true
-          runAsUser: 101
-        image: ghcr.io/abahmed/kwatch:v0.10.0
-        imagePullPolicy: Always
-        volumeMounts:
-        - name: config-volume
-          mountPath: /config
-        env:
+      - env:
         - name: CONFIG_FILE
           value: /config/config.yaml
+        image: ghcr.io/abahmed/kwatch@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        name: kwatch
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
             cpu: 100m
             memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /config
+          name: config-volume
+      restartPolicy: Always
+      securityContext:
+        runAsGroup: 10000
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-kwatch
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: my-kwatch
+        name: config-volume
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -20,5 +20,4 @@
       annotations:
         checksum/config: f9b295a6f8b143e56c38e4b80e290f32cff26c2e0fde9abf71c90505cde664da
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/instance: my-kwatch
@@ -69,4 +68,6 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-kwatch
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -65,4 +65,6 @@
       restartPolicy: Always
       securityContext:
+        annotations:
+          container.apparmor.security.beta.kubernetes.io/kwatch: runtime/default
         runAsGroup: 10000
         runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
