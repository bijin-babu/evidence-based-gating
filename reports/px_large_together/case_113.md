# case_113 · Pod `my-podinfo-jwt-test-3yas5`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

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
| 1 | 20 | checkov 3, kics 7, kubescape 10 | True |
| 2 | 16 | checkov 1, kics 5, kubescape 10 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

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
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,22 @@
 kind: Pod
 metadata:
-  name: my-podinfo-jwt-test-3yas5
+  annotations:
+    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/hook: test-success
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    linkerd.io/inject: disabled
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+    sidecar.istio.io/inject: 'false'
   labels:
-    helm.sh/chart: podinfo-6.7.0
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-podinfo
     app.kubernetes.io/version: 6.7.0
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
-    sidecar.istio.io/inject: 'false'
-    linkerd.io/inject: disabled
-    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/chart: podinfo-6.7.0
+  name: my-podinfo-jwt-test-3yas5
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: tools
-    image: giantswarm/tiny-tools
-    command:
+  - command:
     - sh
     - -c
@@ -30,3 +31,38 @@
     - name: PODINFO_SVC
       value: my-podinfo.default:9898
+    image: giantswarm/tiny-tools@sha256:abcdef1234567890
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    name: tools
+    readinessProbe:
+      httpGet:
+        path: /readiness
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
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
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,21 +2,20 @@
 kind: Pod
 metadata:
-  name: my-podinfo-jwt-test-3yas5
+  annotations:
+    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/hook: test-success
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    linkerd.io/inject: disabled
+    sidecar.istio.io/inject: 'false'
   labels:
-    helm.sh/chart: podinfo-6.7.0
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-podinfo
     app.kubernetes.io/version: 6.7.0
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
-    sidecar.istio.io/inject: 'false'
-    linkerd.io/inject: disabled
-    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/chart: podinfo-6.7.0
+  name: my-podinfo-jwt-test-3yas5
+  namespace: my-namespace
 spec:
   containers:
-  - name: tools
-    image: giantswarm/tiny-tools
-    command:
+  - command:
     - sh
     - -c
@@ -30,3 +29,36 @@
     - name: PODINFO_SVC
       value: my-podinfo.default:9898
+    image: giantswarm/tiny-tools@sha256:abcdef1234567890
+    name: tools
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
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    readinessProbe:
+      httpGet:
+        path: /readiness
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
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
@@ -8,4 +8,5 @@
     linkerd.io/inject: disabled
     sidecar.istio.io/inject: 'false'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/managed-by: Helm
@@ -16,4 +17,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - command:
@@ -30,20 +32,4 @@
       value: my-podinfo.default:9898
     image: giantswarm/tiny-tools@sha256:abcdef1234567890
-    name: tools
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
-        memory: 64Mi
-        cpu: 250m
-      limits:
-        memory: 128Mi
-        cpu: 500m
     livenessProbe:
       httpGet:
@@ -52,4 +38,5 @@
       initialDelaySeconds: 3
       periodSeconds: 3
+    name: tools
     readinessProbe:
       httpGet:
@@ -58,7 +45,22 @@
       initialDelaySeconds: 3
       periodSeconds: 3
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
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
+  serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -7,6 +7,6 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
     linkerd.io/inject: disabled
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
     sidecar.istio.io/inject: 'false'
-    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/managed-by: Helm
@@ -64,3 +64,5 @@
     runAsNonRoot: true
     runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
   serviceAccountName: default
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
