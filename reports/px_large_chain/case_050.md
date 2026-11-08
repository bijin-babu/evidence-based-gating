# case_050 · Pod `my-autocert-test-connection`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/component<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image<br>P1 changed outside security settings: $.spec.networkPolicy<br>P1 serviceAccountName changed: $.spec.serviceAccountName<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – review** |
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – review** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.networkPolicy` | ⚠️ **not a security setting – review** |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – review** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,19 +2,63 @@
 kind: Pod
 metadata:
-  name: my-autocert-test-connection
+  annotations:
+    helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/component: autocert
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
+  name: my-autocert-test-connection
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-autocert:443
     command:
     - wget
-    args:
-    - my-autocert:443
+    image: busybox:1.35.0@sha256:e99e2f729b3b660048c980a1d55c0e30ddc9ca26cea1c6e120327b427128f74f
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    name: wget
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
+      runAsUser: 10001
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls: []
+  serviceAccountName: default
+  networkPolicy:
+    podSelector:
+      matchLabels:
+        app.kubernetes.io/name: autocert
+    policyTypes:
+    - Ingress
+    - Egress
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,19 +2,71 @@
 kind: Pod
 metadata:
-  name: my-autocert-test-connection
+  annotations:
+    helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
+  name: my-autocert-test-connection
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-autocert:443
     command:
     - wget
-    args:
-    - my-autocert:443
+    image: busybox:1.35.0@sha256:e99e2f729b3b660048c980a1d55c0e30ddc9ca26cea1c6e120327b427128f74f
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    name: wget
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
+      runAsUser: 10001
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
+  networkPolicy:
+    podSelector:
+      matchLabels:
+        app.kubernetes.io/name: autocert
+    policyTypes:
+    - Ingress
+    - Egress
+    ingress:
+    - from:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/name: autocert
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/name: autocert
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -9,4 +9,5 @@
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
+    app.kubernetes.io/component: autocert
   name: my-autocert-test-connection
   namespace: custom-namespace
@@ -53,20 +54,6 @@
     seccompProfile:
       type: RuntimeDefault
+    sysctls:
+    - name: net.core.somaxconn
+      value: '1024'
   serviceAccountName: default
-  networkPolicy:
-    podSelector:
-      matchLabels:
-        app.kubernetes.io/name: autocert
-    policyTypes:
-    - Ingress
-    - Egress
-    ingress:
-    - from:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/name: autocert
-    egress:
-    - to:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/name: autocert
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -5,9 +5,9 @@
     helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/component: autocert
     app.kubernetes.io/instance: my-autocert
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/component: autocert
   name: my-autocert-test-connection
   namespace: custom-namespace
@@ -54,6 +54,11 @@
     seccompProfile:
       type: RuntimeDefault
-    sysctls:
-    - name: net.core.somaxconn
-      value: '1024'
+    sysctls: []
   serviceAccountName: default
+  networkPolicy:
+    podSelector:
+      matchLabels:
+        app.kubernetes.io/name: autocert
+    policyTypes:
+    - Ingress
+    - Egress
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -10,4 +10,5 @@
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
+    app.kubernetes.io/part-of: my-application
   name: my-autocert-test-connection
   namespace: custom-namespace
@@ -52,13 +53,8 @@
     runAsNonRoot: true
     runAsUser: 10001
+    seLinuxOptions:
+      level: sandbox
     seccompProfile:
       type: RuntimeDefault
     sysctls: []
   serviceAccountName: default
-  networkPolicy:
-    podSelector:
-      matchLabels:
-        app.kubernetes.io/name: autocert
-    policyTypes:
-    - Ingress
-    - Egress
```
</details>
