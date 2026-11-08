# case_076 · Pod `my-qdrant-test-db-interaction`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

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
| 1 | 21 | checkov 4, kics 7, kubescape 10 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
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
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+    image: registry.suse.com/bci/bci-base@sha256:<IMAGE_DIGEST>
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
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
+    runAsUser: 10000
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
@@ -2,28 +2,59 @@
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
+    image: registry.suse.com/bci/bci-base@sha256:<IMAGE_DIGEST>
+    name: test-script
     volumeMounts:
     - mountPath: /app
       name: test-script
-  volumes:
-  - name: test-script
-    configMap:
-      name: my-qdrant-test-db-interaction
+    securityContext:
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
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
+        - /tmp/healthy
+      initialDelaySeconds: 15
+      periodSeconds: 20
   restartPolicy: Never
   serviceAccountName: my-qdrant
+  automountServiceAccountToken: false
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
@@ -4,4 +4,5 @@
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: qdrant
@@ -14,4 +15,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -19,23 +21,12 @@
     - /app/entrypoint.sh
     image: registry.suse.com/bci/bci-base@sha256:<IMAGE_DIGEST>
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 15
+      periodSeconds: 20
     name: test-script
-    volumeMounts:
-    - mountPath: /app
-      name: test-script
-    securityContext:
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
-      runAsNonRoot: true
-      runAsUser: 1000
-      capabilities:
-        drop:
-        - ALL
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
     readinessProbe:
       exec:
@@ -45,14 +36,28 @@
       initialDelaySeconds: 5
       periodSeconds: 5
-    livenessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/healthy
-      initialDelaySeconds: 15
-      periodSeconds: 20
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
+    volumeMounts:
+    - mountPath: /app
+      name: test-script
   restartPolicy: Never
   serviceAccountName: my-qdrant
-  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 10000
   volumes:
   - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -57,7 +57,7 @@
       name: test-script
   restartPolicy: Never
-  serviceAccountName: my-qdrant
   securityContext:
     runAsUser: 10000
+  serviceAccountName: my-qdrant
   volumes:
   - configMap:
```
</details>
