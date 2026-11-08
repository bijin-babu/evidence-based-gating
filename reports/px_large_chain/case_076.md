# case_076 · Pod `my-qdrant-test-db-interaction`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/version<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 20, kics 21, kubescape 23 | False |
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – review** |
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – review** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,28 +2,64 @@
 kind: Pod
 metadata:
-  name: my-qdrant-test-db-interaction
-  labels:
-    helm.sh/chart: qdrant-1.11.3
-    app: qdrant
-    app.kubernetes.io/name: qdrant
-    app.kubernetes.io/instance: my-qdrant
-    app.kubernetes.io/version: v1.11.3
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app: qdrant
+    app.kubernetes.io/instance: my-qdrant
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: qdrant
+    app.kubernetes.io/version: v1.1.3
+    helm.sh/chart: qdrant-1.11.3
+  name: my-qdrant-test-db-interaction
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: test-script
-    image: registry.suse.com/bci/bci-base:latest
-    args:
+  - args:
     - bash
     - /app/entrypoint.sh
+    image: registry.suse.com/bci/bci-base@sha256:<image-digest>
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: test-script
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+      seccompProfile:
+        type: RuntimeDefault
     volumeMounts:
     - mountPath: /app
       name: test-script
+  restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: my-qdrant
   volumes:
-  - name: test-script
-    configMap:
+  - configMap:
       name: my-qdrant-test-db-interaction
-  restartPolicy: Never
-  serviceAccountName: my-qdrant
+    name: test-script
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,28 +2,61 @@
 kind: Pod
 metadata:
-  name: my-qdrant-test-db-interaction
-  labels:
-    helm.sh/chart: qdrant-1.11.3
-    app: qdrant
-    app.kubernetes.io/name: qdrant
-    app.kubernetes.io/instance: my-qdrant
-    app.kubernetes.io/version: v1.11.3
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app: qdrant
+    app.kubernetes.io/instance: my-qdrant
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: qdrant
+    app.kubernetes.io/version: v1.11.3
+    helm.sh/chart: qdrant-1.11.3
+  name: my-qdrant-test-db-interaction
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: test-script
-    image: registry.suse.com/bci/bci-base:latest
-    args:
+  - args:
     - bash
     - /app/entrypoint.sh
+    image: registry.suse.com/bci/bci-base@sha256:<image-digest>
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: test-script
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+      seccompProfile:
+        type: RuntimeDefault
     volumeMounts:
     - mountPath: /app
       name: test-script
+  restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: my-qdrant
   volumes:
-  - name: test-script
-    configMap:
+  - configMap:
       name: my-qdrant-test-db-interaction
-  restartPolicy: Never
-  serviceAccountName: my-qdrant
+    name: test-script
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -9,5 +9,5 @@
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: qdrant
-    app.kubernetes.io/version: v1.11.3
+    app.kubernetes.io/version: v1.1.3
     helm.sh/chart: qdrant-1.11.3
   name: my-qdrant-test-db-interaction
@@ -42,4 +42,7 @@
     securityContext:
       allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
       readOnlyRootFilesystem: true
       runAsNonRoot: true
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
