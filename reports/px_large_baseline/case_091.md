# case_091 · CronJob `my-okteto-gc`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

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
@@ -35,18 +34,6 @@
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
@@ -60,10 +47,40 @@
             - secretRef:
                 name: my-okteto
-            - secretRef:
-                name: okteto-cloud-secret
-                optional: true
+            image: okteto/backend@sha256:<IMAGE_DIGEST>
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
+              runAsNonRoot: true
+              runAsUser: 1000
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              allowPrivilegeEscalation: false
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
+          securityContext:
+            runAsUser: 10000
+            runAsNonRoot: true
+  schedule: '@hourly'
+  startingDeadlineSeconds: 120
```
