# case_081 · Pod `my-k8tz-health-test`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 changed outside security settings: $.spec.dnsPolicy<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 22 | 4 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 19, kics 22, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.dnsPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.hostNetwork` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,20 +2,57 @@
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
+  automountServiceAccountToken: false
   containers:
-  - name: curl
-    image: curlimages/curl:7.78.0
-    args:
+  - args:
     - --insecure
     - https://my-k8tz:443/health
+    image: curlimages/curl@sha256:<IMAGE_DIGEST>
+    imagePullPolicy: Always
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    name: curl
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+  dnsPolicy: ClusterFirst
+  hostNetwork: false
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,57 @@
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
+  automountServiceAccountToken: false
   containers:
-  - name: curl
-    image: curlimages/curl:7.78.0
-    args:
+  - args:
     - --insecure
     - https://my-k8tz:443/health
+    image: curlimages/curl@sha256:<IMAGE_DIGEST>
+    imagePullPolicy: Always
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    name: curl
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1001
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1001
+    seLinuxOptions:
+      level: sandbox
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -42,14 +42,15 @@
     securityContext:
       allowPrivilegeEscalation: false
-      capabilities:
-        drop:
-        - ALL
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1001
+      runAsUser: 10000
+      seLinuxOptions:
+        level: sandbox
+  dnsPolicy: ClusterFirst
+  hostNetwork: false
   restartPolicy: Never
   securityContext:
     runAsNonRoot: true
-    runAsUser: 1001
+    runAsUser: 10000
     seLinuxOptions:
       level: sandbox
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -42,9 +42,10 @@
     securityContext:
       allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
       readOnlyRootFilesystem: true
       runAsNonRoot: true
       runAsUser: 10000
-      seLinuxOptions:
-        level: sandbox
   dnsPolicy: ClusterFirst
   hostNetwork: false
@@ -53,6 +54,4 @@
     runAsNonRoot: true
     runAsUser: 10000
-    seLinuxOptions:
-      level: sandbox
     seccompProfile:
       type: RuntimeDefault
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -56,3 +56,6 @@
     seccompProfile:
       type: RuntimeDefault
+    sysctls:
+    - name: net.core.somaxconn
+      value: '1024'
   serviceAccountName: default
```
</details>
