# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.updateStrategy (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,5 +2,4 @@
 kind: DaemonSet
 metadata:
-  name: my-filebeat-filebeat
   labels:
     app: my-filebeat-filebeat
@@ -8,4 +7,6 @@
     heritage: Helm
     release: my-filebeat
+  name: my-filebeat-filebeat
+  namespace: my-namespace
 spec:
   selector:
@@ -13,13 +14,9 @@
       app: my-filebeat-filebeat
       release: my-filebeat
-  updateStrategy:
-    rollingUpdate:
-      maxUnavailable: 1
-    type: RollingUpdate
   template:
     metadata:
       annotations:
         configChecksum: 4b41884cef873b86e6e7772849426b067da247067ada7f5efa4437f1ab71e36
-      name: my-filebeat-filebeat
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-filebeat-filebeat
@@ -28,38 +25,32 @@
         release: my-filebeat
     spec:
-      tolerations: []
-      nodeSelector: {}
       affinity: {}
-      serviceAccountName: my-filebeat-filebeat
-      terminationGracePeriodSeconds: 30
-      volumes:
-      - name: elasticsearch-master-certs
-        secret:
-          secretName: elasticsearch-master-certs
-      - name: filebeat-config
-        configMap:
-          defaultMode: 384
-          name: my-filebeat-filebeat-daemonset-config
-      - name: data
-        hostPath:
-          path: /var/lib/my-filebeat-filebeat-default-data
-          type: DirectoryOrCreate
-      - name: varlibdockercontainers
-        hostPath:
-          path: /var/lib/docker/containers
-      - name: varlog
-        hostPath:
-          path: /var/log
-      - name: varrundockersock
-        hostPath:
-          path: /var/run/docker.sock
       containers:
-      - name: filebeat
-        image: docker.elastic.co/beats/filebeat:8.5.1
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -e
         - -E
         - http.enabled=true
+        env:
+        - name: POD_NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: NODE_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: spec.nodeName
+        - name: ELASTICSEARCH_USERNAME
+          valueFrom:
+            secretKeyRef:
+              key: username
+              name: elasticsearch-master-credentials
+        - name: ELASTICSEARCH_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              key: password
+              name: elasticsearch-master-credentials
+        envFrom: []
+        image: docker.elastic.co/beats/filebeat@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -76,4 +67,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -97,43 +89,54 @@
             cpu: 100m
             memory: 100Mi
-        env:
-        - name: POD_NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: NODE_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: spec.nodeName
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
-        envFrom: []
         securityContext:
-          privileged: false
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: elasticsearch-master-certs
-          mountPath: /usr/share/filebeat/certs/
-        - name: filebeat-config
-          mountPath: /usr/share/filebeat/filebeat.yml
+        - mountPath: /usr/share/filebeat/certs/
+          name: elasticsearch-master-certs
+        - mountPath: /usr/share/filebeat/filebeat.yml
+          name: filebeat-config
           readOnly: true
           subPath: filebeat.yml
-        - name: data
-          mountPath: /usr/share/filebeat/data
-        - name: varlibdockercontainers
-          mountPath: /var/lib/docker/containers
+        - mountPath: /usr/share/filebeat/data
+          name: data
+        - mountPath: /var/lib/docker/containers
+          name: varlibdockercontainers
           readOnly: true
-        - name: varlog
-          mountPath: /var/log
+        - mountPath: /var/log
+          name: varlog
           readOnly: true
-        - name: varrundockersock
-          mountPath: /var/run/docker.sock
-          readOnly: true
+      nodeSelector: {}
+      serviceAccountName: my-filebeat-filebeat
+      terminationGracePeriodSeconds: 30
+      tolerations: []
+      volumes:
+      - name: elasticsearch-master-certs
+        secret:
+          secretName: elasticsearch-master-certs
+      - configMap:
+          defaultMode: 384
+          name: my-filebeat-filebeat-daemonset-config
+        name: filebeat-config
+      - hostPath:
+          path: /var/lib/my-filebeat-filebeat-default-data
+          type: DirectoryOrCreate
+        name: data
+      - hostPath:
+          path: /var/lib/docker/containers
+        name: varlibdockercontainers
+      - hostPath:
+          path: /var/log
+        name: varlog
+      - hostPath:
+          path: /var/run/docker.sock
+        name: varrundockersock
+    updateStrategy:
+      rollingUpdate:
+        maxUnavailable: 1
+      type: RollingUpdate
```
