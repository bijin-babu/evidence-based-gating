# case_091 · CronJob `my-okteto-gc`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].env[0].value, $.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom (+3 more)<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.jobTemplate.spec.template.spec.volumes.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 25 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 20, kubescape 25 | False |
| 1 | 21 | checkov 2, kics 6, kubescape 13 | True |
| 2 | 15 | checkov 1, kics 4, kubescape 10 | True |
| 3 | 15 | checkov 1, kics 4, kubescape 10 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.jobTemplate.spec.automountServiceAccountToken` | security setting |
| `$.spec.jobTemplate.spec.template.metadata.annotations` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].readinessProbe` | security setting |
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
+  namespace: custom-namespace
 spec:
   concurrencyPolicy: Forbid
-  startingDeadlineSeconds: 120
-  schedule: '@hourly'
   jobTemplate:
     metadata:
@@ -21,6 +20,10 @@
     spec:
       activeDeadlineSeconds: 3300
+      automountServiceAccountToken: false
       template:
         metadata:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/gc: runtime/default
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
           labels:
             app.kubernetes.io/component: gc
@@ -35,7 +38,68 @@
                     operator: DoesNotExist
                 weight: 50
+          containers:
+          - args:
+            - gc
+            env:
+            - name: OKTETO_INGRESS_INTERNAL_IP
+              valueFrom:
+                fieldRef:
+                  fieldPath: spec.nodeName
+            - name: OKTETO_BUILDKIT_INTERNAL_IP
+              valueFrom:
+                fieldRef:
+                  fieldPath: spec.nodeName
+            envFrom:
+            - configMapRef:
+                name: my-okteto
+            image: okteto/backend@sha256:<image-digest>
+            imagePullPolicy: Always
+            livenessProbe:
+              httpGet:
+                path: /healthz
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
+            name: gc
+            readinessProbe:
+              httpGet:
+                path: /ready
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
+            resources:
+              limits:
+                cpu: 200m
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
+            volumeMounts:
+            - mountPath: /run/secrets/tls
+              name: tls-certs
+              readOnly: true
+            - mountPath: /etc/secrets/my-okteto
+              name: my-okteto-secret
+              readOnly: true
+            - mountPath: /etc/secrets/okteto-cloud-secret
+              name: okteto-cloud-secret
+              readOnly: true
+          nodeSelector: null
+          priorityClassName: null
+          restartPolicy: Never
+          securityContext:
+            apparmorProfile: runtime/default
+            runAsNonRoot: true
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
           serviceAccountName: my-okteto
           tolerations: null
-          nodeSelector: null
           volumes:
           - name: tls-certs
@@ -43,27 +107,11 @@
               defaultMode: 420
               secretName: default-ssl-certificate-selfsigned
-          restartPolicy: Never
-          containers:
-          - name: gc
-            image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
-            args:
-            - gc
-            env:
-            - name: OKTETO_INGRESS_INTERNAL_IP
-              value: $(MY_OKTETO_INGRESS_NGINX_CONTROLLER_SERVICE_HOST)
-            - name: OKTETO_BUILDKIT_INTERNAL_IP
-              value: $(MY_OKTETO_BUILDKIT_SERVICE_HOST)
-            envFrom:
-            - configMapRef:
-                name: my-okteto
-            - secretRef:
-                name: my-okteto
-            - secretRef:
-                name: okteto-cloud-secret
-                optional: true
-            volumeMounts:
-            - name: tls-certs
-              mountPath: /run/secrets/tls
-              readOnly: true
-          priorityClassName: null
+          - name: my-okteto-secret
+            secret:
+              secretName: my-okteto
+          - name: okteto-cloud-secret
+            secret:
+              optional: true
+              secretName: okteto-cloud-secret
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
+  namespace: custom-namespace
 spec:
   concurrencyPolicy: Forbid
-  startingDeadlineSeconds: 120
-  schedule: '@hourly'
   jobTemplate:
     metadata:
@@ -21,6 +20,9 @@
     spec:
       activeDeadlineSeconds: 3300
+      automountServiceAccountToken: false
       template:
         metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
           labels:
             app.kubernetes.io/component: gc
@@ -35,24 +37,16 @@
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
+                fieldRef:
+                  fieldPath: spec.nodeName
             - name: OKTETO_BUILDKIT_INTERNAL_IP
-              value: $(MY_OKTETO_BUILDKIT_SERVICE_HOST)
+              valueFrom:
+                fieldRef:
+                  fieldPath: spec.nodeName
             envFrom:
             - configMapRef:
@@ -63,7 +57,39 @@
                 name: okteto-cloud-secret
                 optional: true
+            image: okteto/backend@sha256:<image-digest>
+            imagePullPolicy: Always
+            name: gc
+            resources:
+              limits:
+                cpu: 200m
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
             volumeMounts:
-            - name: tls-certs
-              mountPath: /run/secrets/tls
+            - mountPath: /run/secrets/tls
+              name: tls-certs
               readOnly: true
+          nodeSelector: null
           priorityClassName: null
+          restartPolicy: Never
+          securityContext:
+            runAsNonRoot: true
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
+          serviceAccountName: my-okteto
+          tolerations: null
+          volumes:
+          - name: tls-certs
+            secret:
+              defaultMode: 420
+              secretName: default-ssl-certificate-selfsigned
+  schedule: '@hourly'
+  startingDeadlineSeconds: 120
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,4 +24,5 @@
         metadata:
           annotations:
+            container.apparmor.security.beta.kubernetes.io/gc: runtime/default
             seccomp.security.alpha.kubernetes.io/pod: runtime/default
           labels:
@@ -52,9 +53,4 @@
             - configMapRef:
                 name: my-okteto
-            - secretRef:
-                name: my-okteto
-            - secretRef:
-                name: okteto-cloud-secret
-                optional: true
             image: okteto/backend@sha256:<image-digest>
             imagePullPolicy: Always
@@ -77,8 +73,27 @@
               name: tls-certs
               readOnly: true
+            - mountPath: /etc/secrets/my-okteto
+              name: my-okteto-secret
+              readOnly: true
+            - mountPath: /etc/secrets/okteto-cloud-secret
+              name: okteto-cloud-secret
+              readOnly: true
+            livenessProbe:
+              httpGet:
+                path: /healthz
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
+            readinessProbe:
+              httpGet:
+                path: /ready
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
           nodeSelector: null
           priorityClassName: null
           restartPolicy: Never
           securityContext:
+            apparmorProfile: runtime/default
             runAsNonRoot: true
             runAsUser: 10001
@@ -92,4 +107,11 @@
               defaultMode: 420
               secretName: default-ssl-certificate-selfsigned
+          - name: my-okteto-secret
+            secret:
+              secretName: my-okteto
+          - name: okteto-cloud-secret
+            secret:
+              optional: true
+              secretName: okteto-cloud-secret
   schedule: '@hourly'
   startingDeadlineSeconds: 120
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -55,5 +55,17 @@
             image: okteto/backend@sha256:<image-digest>
             imagePullPolicy: Always
+            livenessProbe:
+              httpGet:
+                path: /healthz
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
             name: gc
+            readinessProbe:
+              httpGet:
+                path: /ready
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
             resources:
               limits:
@@ -79,16 +91,4 @@
               name: okteto-cloud-secret
               readOnly: true
-            livenessProbe:
-              httpGet:
-                path: /healthz
-                port: 8080
-              initialDelaySeconds: 3
-              periodSeconds: 3
-            readinessProbe:
-              httpGet:
-                path: /ready
-                port: 8080
-              initialDelaySeconds: 3
-              periodSeconds: 3
           nodeSelector: null
           priorityClassName: null
```
</details>
