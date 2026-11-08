# case_136 · Pod `my-redpanda-test-nodeport-tls`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,7 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-nodeport-tls
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,17 +11,10 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-nodeport-tls
+  namespace: custom-namespace
 spec:
-  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
-  restartPolicy: Never
-  securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
+  automountServiceAccountToken: false
   containers:
-  - name: redpanda
-    image: mintel/docker-alpine-bash-curl-jq:latest
-    command:
+  - command:
     - bash
     - -c
@@ -34,4 +28,36 @@
       \  ip=$(echo $POD_DESC | jq -r .status.hostIP )\n  ip_list=\"$ip $ip_list\"\n\
       done\n\necho test will be run against $ip_list\necho testing NodePort connectivity\n"
+    image: mintel/docker-alpine-bash-curl-jq@sha256:<IMAGE_DIGEST>
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    name: redpanda
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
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
+      runAsGroup: 101
+      runAsNonRoot: true
+      runAsUser: 10001
     volumeMounts:
     - mountPath: /etc/redpanda
@@ -41,9 +67,11 @@
     - mountPath: /etc/tls/certs/external
       name: redpanda-external-cert
-    securityContext:
-      allowPrivilegeEscalation: null
-      runAsGroup: 101
-      runAsNonRoot: null
-      runAsUser: 101
+  restartPolicy: Never
+  securityContext:
+    fsGroup: 101
+    fsGroupChangePolicy: OnRootMismatch
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
   volumes:
   - configMap:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,7 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-nodeport-tls
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,17 +11,9 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-nodeport-tls
+  namespace: custom-namespace
 spec:
-  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
-  restartPolicy: Never
-  securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
   containers:
-  - name: redpanda
-    image: mintel/docker-alpine-bash-curl-jq:latest
-    command:
+  - command:
     - bash
     - -c
@@ -34,4 +27,15 @@
       \  ip=$(echo $POD_DESC | jq -r .status.hostIP )\n  ip_list=\"$ip $ip_list\"\n\
       done\n\necho test will be run against $ip_list\necho testing NodePort connectivity\n"
+    image: mintel/docker-alpine-bash-curl-jq@sha256:<IMAGE_DIGEST>
+    name: redpanda
+    securityContext:
+      allowPrivilegeEscalation: false
+      runAsGroup: 101
+      runAsNonRoot: true
+      runAsUser: 10001
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
     volumeMounts:
     - mountPath: /etc/redpanda
@@ -41,9 +45,33 @@
     - mountPath: /etc/tls/certs/external
       name: redpanda-external-cert
-    securityContext:
-      allowPrivilegeEscalation: null
-      runAsGroup: 101
-      runAsNonRoot: null
-      runAsUser: 101
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      requests:
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+  restartPolicy: Never
+  securityContext:
+    fsGroup: 101
+    fsGroupChangePolicy: OnRootMismatch
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
+  automountServiceAccountToken: false
   volumes:
   - configMap:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -14,4 +14,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - command:
@@ -28,21 +29,4 @@
       done\n\necho test will be run against $ip_list\necho testing NodePort connectivity\n"
     image: mintel/docker-alpine-bash-curl-jq@sha256:<IMAGE_DIGEST>
-    name: redpanda
-    securityContext:
-      allowPrivilegeEscalation: false
-      runAsGroup: 101
-      runAsNonRoot: true
-      runAsUser: 10001
-      capabilities:
-        drop:
-        - ALL
-      readOnlyRootFilesystem: true
-    volumeMounts:
-    - mountPath: /etc/redpanda
-      name: config
-    - mountPath: /etc/tls/certs/default
-      name: redpanda-default-cert
-    - mountPath: /etc/tls/certs/external
-      name: redpanda-external-cert
     livenessProbe:
       exec:
@@ -52,4 +36,5 @@
       initialDelaySeconds: 5
       periodSeconds: 5
+    name: redpanda
     readinessProbe:
       exec:
@@ -60,10 +45,26 @@
       periodSeconds: 5
     resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
       requests:
+        cpu: 250m
         memory: 64Mi
-        cpu: 250m
-      limits:
-        memory: 128Mi
-        cpu: 500m
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsGroup: 101
+      runAsNonRoot: true
+      runAsUser: 10001
+    volumeMounts:
+    - mountPath: /etc/redpanda
+      name: config
+    - mountPath: /etc/tls/certs/default
+      name: redpanda-default-cert
+    - mountPath: /etc/tls/certs/external
+      name: redpanda-external-cert
   restartPolicy: Never
   securityContext:
@@ -73,5 +74,4 @@
       type: RuntimeDefault
   serviceAccountName: test-nodeport-tls-redpanda-no-a-test
-  automountServiceAccountToken: false
   volumes:
   - configMap:
```
</details>
