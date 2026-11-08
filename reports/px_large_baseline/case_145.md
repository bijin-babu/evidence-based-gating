# case_145 · Deployment `my-openebs-ndm-operator`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[4].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,51 +2,36 @@
 kind: Deployment
 metadata:
-  name: my-openebs-ndm-operator
   labels:
     app: openebs
     chart: openebs-3.10.0
-    release: my-openebs
+    component: ndm-operator
     heritage: Helm
-    component: ndm-operator
+    name: ndm-operator
     openebs.io/component-name: ndm-operator
     openebs.io/version: 3.10.0
-    name: ndm-operator
+    release: my-openebs
+  name: my-openebs-ndm-operator
+  namespace: openebs
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
-    rollingUpdate: null
   selector:
     matchLabels:
       app: openebs
       release: my-openebs
+  strategy:
+    rollingUpdate: null
+    type: Recreate
   template:
     metadata:
       labels:
         app: openebs
-        release: my-openebs
         component: ndm-operator
         name: ndm-operator
         openebs.io/component-name: ndm-operator
         openebs.io/version: 3.10.0
+        release: my-openebs
     spec:
-      serviceAccountName: my-openebs
       containers:
-      - name: my-openebs-ndm-operator
-        image: openebs/node-disk-operator:2.1.0
-        imagePullPolicy: IfNotPresent
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8585
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8585
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           valueFrom:
@@ -64,3 +49,46 @@
           value: node-disk-operator
         - name: CLEANUP_JOB_IMAGE
-          value: openebs/linux-utils:3.5.0
+          value: openebs/linux-utils@sha256:<digest>
+        image: openebs/node-disk-operator@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8585
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: my-openebs-ndm-operator
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8585
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - name: var-lib-openebs
+          mountPath: /var/lib/openebs
+          readOnly: true
+      serviceAccountName: my-openebs
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      volumes:
+      - name: var-lib-openebs
+        emptyDir: {}
```
