# case_081 · Pod `my-k8tz-health-test`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 19 | checkov 19 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
@@ -2,20 +2,52 @@
 kind: Pod
 metadata:
+  annotations:
+    helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-k8tz
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8tz
+    app.kubernetes.io/version: 0.16.2
+    helm.sh/chart: k8tz-0.16.2
   name: my-k8tz-health-test
   namespace: k8tz
-  labels:
-    helm.sh/chart: k8tz-0.16.2
-    app.kubernetes.io/name: k8tz
-    app.kubernetes.io/instance: my-k8tz
-    app.kubernetes.io/version: 0.16.2
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: curl
-    image: curlimages/curl:7.78.0
-    args:
+  - args:
     - --insecure
     - https://my-k8tz:443/health
+    image: curlimages/curl@sha256:<DIGEST>
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: curl
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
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
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,51 @@
 kind: Pod
 metadata:
+  annotations:
+    helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-k8tz
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8tz
+    app.kubernetes.io/version: 0.16.2
+    helm.sh/chart: k8tz-0.16.2
   name: my-k8tz-health-test
   namespace: k8tz
-  labels:
-    helm.sh/chart: k8tz-0.16.2
-    app.kubernetes.io/name: k8tz
-    app.kubernetes.io/instance: my-k8tz
-    app.kubernetes.io/version: 0.16.2
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test
 spec:
   containers:
-  - name: curl
-    image: curlimages/curl:7.78.0
-    args:
+  - args:
     - --insecure
     - https://my-k8tz:443/health
+    image: curlimages/curl@sha256:<DIGEST>
+    name: curl
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        memory: 128Mi
+        cpu: 100m
+      limits:
+        memory: 256Mi
+        cpu: 200m
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+  automountServiceAccountToken: false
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
     app.kubernetes.io/instance: my-k8tz
@@ -13,4 +14,5 @@
   namespace: k8tz
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -18,20 +20,11 @@
     - https://my-k8tz:443/health
     image: curlimages/curl@sha256:<DIGEST>
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
     name: curl
-    securityContext:
-      runAsNonRoot: true
-      runAsUser: 1000
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
-      capabilities:
-        drop:
-        - ALL
-    resources:
-      requests:
-        memory: 128Mi
-        cpu: 100m
-      limits:
-        memory: 256Mi
-        cpu: 200m
     readinessProbe:
       httpGet:
@@ -40,13 +33,21 @@
       initialDelaySeconds: 5
       periodSeconds: 10
-    livenessProbe:
-      httpGet:
-        path: /health
-        port: 443
-      initialDelaySeconds: 5
-      periodSeconds: 10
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
   restartPolicy: Never
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
-  automountServiceAccountToken: false
+    runAsUser: 10000
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
