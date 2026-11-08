# case_027 · Pod `my-autocert-step-certificates-test-connection`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,23 +2,58 @@
 kind: Pod
 metadata:
-  name: my-autocert-step-certificates-test-connection
-  namespace: default
-  labels:
-    helm.sh/chart: step-certificates-1.25.0
-    app.kubernetes.io/name: step-certificates
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/version: 0.25.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: step-certificates
+    app.kubernetes.io/version: 0.25.0
+    helm.sh/chart: step-certificates-1.25.0
+  name: my-autocert-step-certificates-test-connection
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: curl
-    image: alpine/curl
-    command:
-    - curl
-    args:
+  - args:
     - -s
     - -k
     - https://my-autocert-step-certificates:443/health
+    command:
+    - curl
+    image: alpine/curl@sha256:<IMAGE_DIGEST>
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: curl
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 10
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
+      runAsUser: 10001
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,23 +2,58 @@
 kind: Pod
 metadata:
-  name: my-autocert-step-certificates-test-connection
-  namespace: default
-  labels:
-    helm.sh/chart: step-certificates-1.25.0
-    app.kubernetes.io/name: step-certificates
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/version: 0.25.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: step-certificates
+    app.kubernetes.io/version: 0.25.0
+    helm.sh/chart: step-certificates-1.25.0
+  name: my-autocert-step-certificates-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: curl
-    image: alpine/curl
-    command:
-    - curl
-    args:
+  - args:
     - -s
     - -k
     - https://my-autocert-step-certificates:443/health
+    command:
+    - curl
+    image: alpine/curl@sha256:<IMAGE_DIGEST>
+    name: curl
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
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
+      periodSeconds: 10
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsUser: 10001
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -13,4 +13,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -21,5 +22,26 @@
     - curl
     image: alpine/curl@sha256:<IMAGE_DIGEST>
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 5
+      periodSeconds: 10
     name: curl
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 500m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -30,30 +52,8 @@
       runAsNonRoot: true
       runAsUser: 10001
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 500m
-        memory: 256Mi
-    readinessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/healthy
-      initialDelaySeconds: 5
-      periodSeconds: 10
-    livenessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/alive
-      initialDelaySeconds: 5
-      periodSeconds: 10
   restartPolicy: Never
   securityContext:
+    runAsNonRoot: true
     runAsUser: 10001
-    runAsNonRoot: true
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
```
</details>
