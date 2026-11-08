# case_091 · CronJob `my-okteto-gc`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].env[0].value, $.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom (+2 more)<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.jobTemplate.spec.template.spec.volumes.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 2 |
| kics | 20 | 6 |
| kubescape | 25 | 13 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 20, kubescape 25 | False |
| 1 | 23 | checkov 3, kics 7, kubescape 13 | True |
| 2 | 21 | checkov 2, kics 6, kubescape 13 | True |
| 3 | 21 | checkov 2, kics 6, kubescape 13 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.jobTemplate.spec.automountServiceAccountToken` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,15 @@
 kind: CronJob
 metadata:
-  name: my-okteto-gc
   labels:
     app.kubernetes.io/component: gc
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-gc
-    helm.sh/chart: okteto-1.24.2
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-gc
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-gc
+  namespace: my-namespace
 spec:
   concurrencyPolicy: Forbid
-  startingDeadlineSeconds: 120
-  schedule: '@hourly'
   jobTemplate:
     metadata:
@@ -21,4 +20,5 @@
     spec:
       activeDeadlineSeconds: 3300
+      automountServiceAccountToken: false
       template:
         metadata:
@@ -35,24 +35,18 @@
                     operator: DoesNotExist
                 weight: 50
-          serviceAccountName: my-okteto
-          tolerations: null
-          nodeSelector: null
-          volumes:
-          - name: tls-certs
-            secret:
-              defaultMode: 420
-              secretName: default-ssl-certificate-selfsigned
-          restartPolicy: Never
           containers:
-          - name: gc
-            image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
-            args:
+          - args:
             - gc
             env:
             - name: OKTETO_INGRESS_INTERNAL_IP
-              value: $(MY_OKTETO_INGRESS_NGINX_CONTROLLER_SERVICE_HOST)
+              valueFrom:
+                secretKeyRef:
+                  key: ingress-internal-ip
+                  name: my-okteto
             - name: OKTETO_BUILDKIT_INTERNAL_IP
-              value: $(MY_OKTETO_BUILDKIT_SERVICE_HOST)
+              valueFrom:
+                secretKeyRef:
+                  key: buildkit-internal-ip
+                  name: my-okteto
             envFrom:
             - configMapRef:
@@ -63,7 +57,53 @@
                 name: okteto-cloud-secret
                 optional: true
+            image: okteto/backend@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            name: gc
+            resources:
+              limits:
+                cpu: 500m
+                memory: 512Mi
+              requests:
+                cpu: 200m
+                memory: 256Mi
+            securityContext:
+              allowPrivilegeEscalation: false
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              runAsNonRoot: true
+              runAsUser: 10000
             volumeMounts:
-            - name: tls-certs
-              mountPath: /run/secrets/tls
+            - mountPath: /run/secrets/tls
+              name: tls-certs
               readOnly: true
+            - mountPath: /run/secrets/okteto-ingress-internal-ip
+              name: ingress-internal-ip-secret
+              readOnly: true
+            - mountPath: /run/secrets/okteto-buildkit-internal-ip
+              name: buildkit-internal-ip-secret
+              readOnly: true
+          nodeSelector: null
           priorityClassName: null
+          restartPolicy: Never
+          securityContext:
+            runAsNonRoot: true
+            runAsUser: 10000
+            seccompProfile:
+              type: RuntimeDefault
+          serviceAccountName: my-okteto
+          tolerations: null
+          volumes:
+          - name: tls-certs
+            secret:
+              defaultMode: 420
+              secretName: default-ssl-certificate-selfsigned
+          - name: ingress-internal-ip-secret
+            secret:
+              secretName: my-okteto
+          - name: buildkit-internal-ip-secret
+            secret:
+              secretName: my-okteto
+  schedule: '@hourly'
+  startingDeadlineSeconds: 120
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,16 +2,15 @@
 kind: CronJob
 metadata:
-  name: my-okteto-gc
   labels:
     app.kubernetes.io/component: gc
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-gc
-    helm.sh/chart: okteto-1.24.2
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-gc
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-gc
+  namespace: my-namespace
 spec:
   concurrencyPolicy: Forbid
-  startingDeadlineSeconds: 120
-  schedule: '@hourly'
   jobTemplate:
     metadata:
@@ -35,24 +34,18 @@
                     operator: DoesNotExist
                 weight: 50
-          serviceAccountName: my-okteto
-          tolerations: null
-          nodeSelector: null
-          volumes:
-          - name: tls-certs
-            secret:
-              defaultMode: 420
-              secretName: default-ssl-certificate-selfsigned
-          restartPolicy: Never
           containers:
-          - name: gc
-            image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
-            args:
+          - args:
             - gc
             env:
             - name: OKTETO_INGRESS_INTERNAL_IP
-              value: $(MY_OKTETO_INGRESS_NGINX_CONTROLLER_SERVICE_HOST)
+              valueFrom:
+                secretKeyRef:
+                  name: my-okteto
+                  key: ingress-internal-ip
             - name: OKTETO_BUILDKIT_INTERNAL_IP
-              value: $(MY_OKTETO_BUILDKIT_SERVICE_HOST)
+              valueFrom:
+                secretKeyRef:
+                  name: my-okteto
+                  key: buildkit-internal-ip
             envFrom:
             - configMapRef:
@@ -63,7 +56,42 @@
                 name: okteto-cloud-secret
                 optional: true
+            image: okteto/backend@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            name: gc
+            resources:
+              limits:
+                cpu: 500m
+                memory: 512Mi
+              requests:
+                cpu: 200m
+                memory: 256Mi
+            securityContext:
+              allowPrivilegeEscalation: false
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              runAsNonRoot: true
+              runAsUser: 1000
             volumeMounts:
-            - name: tls-certs
-              mountPath: /run/secrets/tls
+            - mountPath: /run/secrets/tls
+              name: tls-certs
               readOnly: true
+          nodeSelector: null
           priorityClassName: null
+          restartPolicy: Never
+          serviceAccountName: my-okteto
+          tolerations: null
+          volumes:
+          - name: tls-certs
+            secret:
+              defaultMode: 420
+              secretName: default-ssl-certificate-selfsigned
+          securityContext:
+            runAsUser: 1000
+            runAsNonRoot: true
+            seccompProfile:
+              type: RuntimeDefault
+      automountServiceAccountToken: false
+  schedule: '@hourly'
+  startingDeadlineSeconds: 120
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -20,4 +20,5 @@
     spec:
       activeDeadlineSeconds: 3300
+      automountServiceAccountToken: false
       template:
         metadata:
@@ -41,11 +42,11 @@
               valueFrom:
                 secretKeyRef:
+                  key: ingress-internal-ip
                   name: my-okteto
-                  key: ingress-internal-ip
             - name: OKTETO_BUILDKIT_INTERNAL_IP
               valueFrom:
                 secretKeyRef:
+                  key: buildkit-internal-ip
                   name: my-okteto
-                  key: buildkit-internal-ip
             envFrom:
             - configMapRef:
@@ -73,12 +74,23 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
-              runAsUser: 1000
+              runAsUser: 10000
             volumeMounts:
             - mountPath: /run/secrets/tls
               name: tls-certs
               readOnly: true
+            - mountPath: /run/secrets/okteto-ingress-internal-ip
+              name: ingress-internal-ip-secret
+              readOnly: true
+            - mountPath: /run/secrets/okteto-buildkit-internal-ip
+              name: buildkit-internal-ip-secret
+              readOnly: true
           nodeSelector: null
           priorityClassName: null
           restartPolicy: Never
+          securityContext:
+            runAsNonRoot: true
+            runAsUser: 10000
+            seccompProfile:
+              type: RuntimeDefault
           serviceAccountName: my-okteto
           tolerations: null
@@ -88,10 +100,10 @@
               defaultMode: 420
               secretName: default-ssl-certificate-selfsigned
-          securityContext:
-            runAsUser: 1000
-            runAsNonRoot: true
-            seccompProfile:
-              type: RuntimeDefault
-      automountServiceAccountToken: false
+          - name: ingress-internal-ip-secret
+            secret:
+              secretName: my-okteto
+          - name: buildkit-internal-ip-secret
+            secret:
+              secretName: my-okteto
   schedule: '@hourly'
   startingDeadlineSeconds: 120
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
