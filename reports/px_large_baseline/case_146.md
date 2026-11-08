# case_146 · StatefulSet `my-graylog`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,60 +2,32 @@
 kind: StatefulSet
 metadata:
-  name: my-graylog
   labels:
-    helm.sh/chart: graylog-2.3.9
-    app.kubernetes.io/name: graylog
     app.kubernetes.io/instance: my-graylog
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: graylog
     app.kubernetes.io/version: 5.2.6
+    helm.sh/chart: graylog-2.3.9
+  name: my-graylog
+  namespace: my-namespace
 spec:
-  serviceName: my-graylog
   replicas: 1
   selector:
     matchLabels:
-      app.kubernetes.io/name: graylog
       app.kubernetes.io/instance: my-graylog
       app.kubernetes.io/managed-by: Helm
-  updateStrategy:
-    type: RollingUpdate
+      app.kubernetes.io/name: graylog
+  serviceName: my-graylog
   template:
     metadata:
+      annotations: null
       labels:
-        helm.sh/chart: graylog-2.3.9
-        app.kubernetes.io/name: graylog
         app.kubernetes.io/instance: my-graylog
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: graylog
         app.kubernetes.io/version: 5.2.6
-      annotations: null
+        helm.sh/chart: graylog-2.3.9
     spec:
-      serviceAccountName: my-graylog
-      securityContext:
-        fsGroup: 1100
-        fsGroupChangePolicy: Always
-      initContainers:
-      - name: setup
-        image: alpine
-        imagePullPolicy: IfNotPresent
-        command:
-        - /bin/sh
-        - -c
-        - 'rm -rf /usr/share/graylog/data/journal/lost+found
-
-          GRAYLOG_HOME=/usr/share/graylog
-
-          chown -R 1100:1100 ${GRAYLOG_HOME}/data/
-
-          '
-        securityContext:
-          runAsUser: 0
-        env: null
-        volumeMounts:
-        - name: journal
-          mountPath: /usr/share/graylog/data/journal
       containers:
-      - name: graylog-server
-        image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /entrypoint.sh
         env:
@@ -71,14 +43,45 @@
           valueFrom:
             secretKeyRef:
+              key: graylog-password-secret
               name: my-graylog
-              key: graylog-password-secret
         - name: GRAYLOG_ROOT_PASSWORD_SHA2
           valueFrom:
             secretKeyRef:
+              key: graylog-password-sha2
               name: my-graylog
-              key: graylog-password-sha2
+        image: graylog/graylog@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /api/system/lbstatus
+            port: 9000
+          initialDelaySeconds: 0
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 5
+        name: graylog-server
+        ports:
+        - containerPort: 9000
+          name: graylog
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /api/system/lbstatus
+            port: 9000
+          initialDelaySeconds: 0
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: '1'
+            memory: 16Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: false
+          readOnlyRootFilesystem: true
           runAsGroup: 1100
           runAsNonRoot: true
@@ -86,66 +89,78 @@
           seccompProfile:
             type: RuntimeDefault
-        ports:
-        - containerPort: 9000
-          name: graylog
-        resources:
-          limits:
-            cpu: '1'
-          requests:
-            cpu: 200m
-            memory: 512Mi
+          capabilities:
+            drop:
+            - ALL
         startupProbe:
+          failureThreshold: 3
           httpGet:
             path: /api/system/lbstatus
             port: 9000
           periodSeconds: 60
-          failureThreshold: 3
-          successThreshold: 1
-          timeoutSeconds: 5
-        livenessProbe:
-          httpGet:
-            path: /api/system/lbstatus
-            port: 9000
-          initialDelaySeconds: 0
-          periodSeconds: 30
-          failureThreshold: 3
-          successThreshold: 1
-          timeoutSeconds: 5
-        readinessProbe:
-          httpGet:
-            path: /api/system/lbstatus
-            port: 9000
-          initialDelaySeconds: 0
-          periodSeconds: 10
-          failureThreshold: 3
           successThreshold: 1
           timeoutSeconds: 5
         volumeMounts:
-        - name: journal
-          mountPath: /usr/share/graylog/data/journal
-        - name: config
-          mountPath: /usr/share/graylog/config
-        - name: entrypoint
-          mountPath: /entrypoint.sh
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
+        - mountPath: /usr/share/graylog/config
+          name: config
+        - mountPath: /entrypoint.sh
+          name: entrypoint
           subPath: entrypoint.sh
+      initContainers:
+      - command:
+        - /bin/sh
+        - -c
+        - 'rm -rf /usr/share/graylog/data/journal/lost+found
+
+          GRAYLOG_HOME=/usr/share/graylog
+
+          chown -R 1100:1100 ${GRAYLOG_HOME}/data/
+
+          '
+        env: null
+        image: alpine@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: setup
+        securityContext:
+          runAsUser: 0
+          allowPrivilegeEscalation: false
+        resources:
+          limits:
+            cpu: 500m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 64Mi
+        volumeMounts:
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
+      securityContext:
+        fsGroup: 1100
+        fsGroupChangePolicy: Always
+        runAsUser: 10000
+      serviceAccountName: my-graylog
+      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 120
       volumes:
-      - name: config
-        configMap:
-          name: my-graylog
+      - configMap:
           items:
           - key: graylog.conf
+            mode: 292
             path: graylog.conf
+          - key: log4j2.xml
             mode: 292
-          - key: log4j2.xml
             path: log4j2.xml
-            mode: 292
-      - name: entrypoint
-        configMap:
           name: my-graylog
+        name: config
+      - configMap:
           items:
           - key: entrypoint.sh
+            mode: 365
             path: entrypoint.sh
-            mode: 365
+          name: my-graylog
+        name: entrypoint
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
```
