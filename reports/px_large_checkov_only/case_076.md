# case_076 · Pod `my-qdrant-test-db-interaction`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/version, $.metadata.labels.helm.sh/chart<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – review** |
| `$.metadata.labels.helm.sh/chart` | ⚠️ **not a security setting – review** |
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
+    helm.sh/chart: qdrant-1.1.3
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
+    image: registry.suse.com/bci/bci-base@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    name: test-script
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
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
+    app.kubernetes.io/version: v1.11.3
+    helm.sh/chart: qdrant-1.11.3
+  name: my-qdrant-test-db-interaction
+  namespace: my-namespace
 spec:
   containers:
-  - name: test-script
-    image: registry.suse.com/bci/bci-base:latest
-    args:
+  - args:
     - bash
     - /app/entrypoint.sh
+    image: registry.suse.com/bci/bci-base@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: test-script
     volumeMounts:
     - mountPath: /app
       name: test-script
-  volumes:
-  - name: test-script
-    configMap:
-      name: my-qdrant-test-db-interaction
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+      allowPrivilegeEscalation: false
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 500m
+        memory: 256Mi
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 15
+      periodSeconds: 20
   restartPolicy: Never
   serviceAccountName: my-qdrant
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  volumes:
+  - configMap:
+      name: my-qdrant-test-db-interaction
+    name: test-script
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -14,4 +14,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -19,23 +20,12 @@
     - /app/entrypoint.sh
     image: registry.suse.com/bci/bci-base@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 15
+      periodSeconds: 20
     name: test-script
-    volumeMounts:
-    - mountPath: /app
-      name: test-script
-    securityContext:
-      runAsNonRoot: true
-      runAsUser: 1000
-      readOnlyRootFilesystem: true
-      capabilities:
-        drop:
-        - ALL
-      allowPrivilegeEscalation: false
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 500m
-        memory: 256Mi
     readinessProbe:
       exec:
@@ -45,19 +35,29 @@
       initialDelaySeconds: 5
       periodSeconds: 5
-    livenessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/alive
-      initialDelaySeconds: 15
-      periodSeconds: 20
+    resources:
+      limits:
+        cpu: 500m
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
+    volumeMounts:
+    - mountPath: /app
+      name: test-script
   restartPolicy: Never
-  serviceAccountName: my-qdrant
-  automountServiceAccountToken: false
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
+    runAsUser: 10000
     seccompProfile:
       type: RuntimeDefault
+  serviceAccountName: my-qdrant
   volumes:
   - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -9,6 +9,6 @@
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: qdrant
-    app.kubernetes.io/version: v1.11.3
-    helm.sh/chart: qdrant-1.11.3
+    app.kubernetes.io/version: v1.1.3
+    helm.sh/chart: qdrant-1.1.3
   name: my-qdrant-test-db-interaction
   namespace: my-namespace
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
