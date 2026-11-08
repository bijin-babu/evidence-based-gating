# case_091 · CronJob `my-okteto-gc`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.jobTemplate.spec.template.spec.volumes.length<br>P1 changed outside security settings: $.spec.schedule, $.spec.startingDeadlineSeconds<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.jobTemplate.spec.template.metadata.annotations` | security setting |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.schedule` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.startingDeadlineSeconds` | ⚠️ **not a security setting – blocks gate v2** |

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
@@ -23,8 +22,14 @@
       template:
         metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: docker/default
           labels:
             app.kubernetes.io/component: gc
             app.kubernetes.io/part-of: okteto
         spec:
+          securityContext:
+            runAsUser: 10000
+            runAsNonRoot: true
+            runAsGroup: 3000
           affinity:
             nodeAffinity:
@@ -35,18 +40,7 @@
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
+          automountServiceAccountToken: false
           containers:
-          - name: gc
-            image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
-            args:
+          - args:
             - gc
             env:
@@ -58,12 +52,41 @@
             - configMapRef:
                 name: my-okteto
-            - secretRef:
-                name: my-okteto
-            - secretRef:
-                name: okteto-cloud-secret
-                optional: true
             volumeMounts:
-            - name: tls-certs
-              mountPath: /run/secrets/tls
+            - mountPath: /run/secrets/tls
+              name: tls-certs
               readOnly: true
+            image: okteto/backend@sha256:<image-digest>
+            imagePullPolicy: Always
+            name: gc
+            resources:
+              limits:
+                cpu: 500m
+                memory: 256Mi
+              requests:
+                cpu: 100m
+                memory: 128Mi
+            securityContext:
+              allowPrivilegeEscalation: false
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              runAsNonRoot: true
+              runAsUser: 10000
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
+          - name: okteto-cloud-secret
+            secret:
+              secretName: okteto-cloud-secret
+              optional: true
+          - name: my-okteto
+            configMap:
+              name: my-okteto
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
@@ -26,4 +25,6 @@
             app.kubernetes.io/component: gc
             app.kubernetes.io/part-of: okteto
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: docker/default
         spec:
           affinity:
@@ -35,18 +36,6 @@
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
@@ -63,7 +52,37 @@
                 name: okteto-cloud-secret
                 optional: true
+            image: okteto/backend@sha256:<image-digest>
+            imagePullPolicy: Always
+            name: gc
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 500m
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
+          automountServiceAccountToken: false
+      schedule: '@hourly'
+      startingDeadlineSeconds: 120
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -22,10 +22,14 @@
       template:
         metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: docker/default
           labels:
             app.kubernetes.io/component: gc
             app.kubernetes.io/part-of: okteto
-          annotations:
-            seccomp.security.alpha.kubernetes.io/pod: docker/default
         spec:
+          securityContext:
+            runAsUser: 10000
+            runAsNonRoot: true
+            runAsGroup: 3000
           affinity:
             nodeAffinity:
@@ -36,4 +40,5 @@
                     operator: DoesNotExist
                 weight: 50
+          automountServiceAccountToken: false
           containers:
           - args:
@@ -47,19 +52,18 @@
             - configMapRef:
                 name: my-okteto
-            - secretRef:
-                name: my-okteto
-            - secretRef:
-                name: okteto-cloud-secret
-                optional: true
+            volumeMounts:
+            - mountPath: /run/secrets/tls
+              name: tls-certs
+              readOnly: true
             image: okteto/backend@sha256:<image-digest>
             imagePullPolicy: Always
             name: gc
             resources:
+              limits:
+                cpu: 500m
+                memory: 256Mi
               requests:
                 cpu: 100m
                 memory: 128Mi
-              limits:
-                cpu: 500m
-                memory: 256Mi
             securityContext:
               allowPrivilegeEscalation: false
@@ -69,9 +73,5 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
-              runAsUser: 1000
-            volumeMounts:
-            - mountPath: /run/secrets/tls
-              name: tls-certs
-              readOnly: true
+              runAsUser: 10000
           nodeSelector: null
           priorityClassName: null
@@ -84,5 +84,9 @@
               defaultMode: 420
               secretName: default-ssl-certificate-selfsigned
-          automountServiceAccountToken: false
-      schedule: '@hourly'
-      startingDeadlineSeconds: 120
+          - name: okteto-cloud-secret
+            secret:
+              secretName: okteto-cloud-secret
+              optional: true
+          - name: my-okteto
+            configMap:
+              name: my-okteto
```
</details>
