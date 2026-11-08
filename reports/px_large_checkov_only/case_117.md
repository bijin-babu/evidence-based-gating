# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[5].mountPath (+2 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes[5].hostPath, $.spec.template.spec.volumes[5].name (+1 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[5].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[5].subPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes[5].hostPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[5].secret` | ⚠️ **not a security setting – blocks gate v2** |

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
@@ -28,38 +25,23 @@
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
+      automountServiceAccountToken: false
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
+        envFrom: []
+        image: docker.elastic.co/beats/filebeat@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -76,4 +58,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -97,43 +80,67 @@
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
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
-          runAsUser: 0
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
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
+        - mountPath: /etc/elasticsearch-credentials/username
+          name: elasticsearch-master-credentials
           readOnly: true
+          subPath: username
+        - mountPath: /etc/elasticsearch-credentials/password
+          name: elasticsearch-master-credentials
+          readOnly: true
+          subPath: password
+      nodeSelector: {}
+      securityContext:
+        fsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 1000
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
+      - name: elasticsearch-master-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
@@ -28,38 +25,33 @@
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
+      automountServiceAccountToken: false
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
+        image: docker.elastic.co/beats/filebeat@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -76,4 +68,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -97,43 +90,52 @@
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
+          allowPrivilegeEscalation: false
           privileged: false
-          runAsUser: 0
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          capabilities:
+            drop:
+            - ALL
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
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -92,11 +92,11 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
           readOnlyRootFilesystem: true
           runAsNonRoot: true
           runAsUser: 10000
-          capabilities:
-            drop:
-            - ALL
         volumeMounts:
         - mountPath: /usr/share/filebeat/certs/
@@ -114,5 +114,17 @@
           name: varlog
           readOnly: true
+        - mountPath: /etc/elasticsearch-credentials/username
+          name: elasticsearch-master-credentials
+          subPath: username
+          readOnly: true
+        - mountPath: /etc/elasticsearch-credentials/password
+          name: elasticsearch-master-credentials
+          subPath: password
+          readOnly: true
       nodeSelector: {}
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        fsGroup: 1000
       serviceAccountName: my-filebeat-filebeat
       terminationGracePeriodSeconds: 30
@@ -136,4 +148,7 @@
           path: /var/log
         name: varlog
+      - name: elasticsearch-master-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
   updateStrategy:
     rollingUpdate:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -41,14 +41,4 @@
             fieldRef:
               fieldPath: spec.nodeName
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
         envFrom: []
         image: docker.elastic.co/beats/filebeat@sha256:<IMAGE_DIGEST>
@@ -116,15 +106,15 @@
         - mountPath: /etc/elasticsearch-credentials/username
           name: elasticsearch-master-credentials
+          readOnly: true
           subPath: username
-          readOnly: true
         - mountPath: /etc/elasticsearch-credentials/password
           name: elasticsearch-master-credentials
+          readOnly: true
           subPath: password
-          readOnly: true
       nodeSelector: {}
       securityContext:
+        fsGroup: 1000
+        runAsNonRoot: true
         runAsUser: 1000
-        runAsNonRoot: true
-        fsGroup: 1000
       serviceAccountName: my-filebeat-filebeat
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -54,8 +54,8 @@
 
               '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
+        failureThreshold: 3
+        initialDelaySeconds: 10
+        periodSeconds: 10
+        timeoutSeconds: 5
         name: filebeat
         readinessProbe:
@@ -69,8 +69,4 @@
 
               '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
         resources:
           limits:
```
</details>
