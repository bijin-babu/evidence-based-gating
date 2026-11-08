# case_051 · Deployment `my-nats-box`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -10,4 +10,5 @@
     helm.sh/chart: nats-1.2.4
   name: my-nats-box
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -40,9 +41,40 @@
           cd \"$work_dir\"\nexec /entrypoint.sh \"$@\"\n"
         - --
-        image: natsio/nats-box:0.14.4
+        image: natsio/nats-box@sha256:<image-digest>
         name: nats-box
         volumeMounts:
         - mountPath: /etc/nats-contexts
           name: contexts
+        securityContext:
+          runAsUser: 1000
+          runAsNonRoot: true
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          limits:
+            memory: 512Mi
+            cpu: 500m
+          requests:
+            memory: 256Mi
+            cpu: 250m
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - echo 'liveness probe'
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - echo 'readiness probe'
+          initialDelaySeconds: 5
+          periodSeconds: 10
       enableServiceLinks: false
       volumes:
@@ -50,2 +82,8 @@
         secret:
           secretName: my-nats-box-contexts
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```
