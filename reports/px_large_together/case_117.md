# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.updateStrategy (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[0].readOnly, $.spec.template.spec.containers[0].volumeMounts[5].mountPath (+1 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes[3].hostPath.type, $.spec.template.spec.volumes[4].hostPath.type (+3 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |
| kics | 18 | 8 |
| kubescape | 19 | 13 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 15, kics 18, kubescape 19 | False |
| 1 | 26 | checkov 4, kics 9, kubescape 13 | True |
| 2 | 20 | checkov 1, kics 7, kubescape 12 | True |
| 3 | 23 | checkov 2, kics 8, kubescape 13 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts[0].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[5].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes[3].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[4].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[5].hostPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[5].secret` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: logging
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
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+              name: elasticsearch-master-credentials
+              key: username
+        - name: ELASTICSEARCH_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              name: elasticsearch-master-credentials
+              key: password
+        envFrom: []
+        image: docker.elastic.co/beats/filebeat:8.5.1@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -67,7 +59,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
+            - 'curl --fail 127.0.0.1:5066
 
               '
@@ -76,4 +66,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -81,7 +72,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
+            - 'filebeat test output
 
               '
@@ -97,43 +86,62 @@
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
+          runAsUser: 10000
         volumeMounts:
-        - name: elasticsearch-master-certs
-          mountPath: /usr/share/filebeat/certs/
-        - name: filebeat-config
-          mountPath: /usr/share/filebeat/filebeat.yml
+        - mountPath: /usr/share/filebeat/certs/
+          name: elasticsearch-master-certs
+          readOnly: true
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
+        - mountPath: /etc/secrets/elasticsearch-master-credentials
+          name: elasticsearch-master-credentials
           readOnly: true
+      nodeSelector: {}
+      securityContext:
+        runAsUser: 10000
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
+          type: Directory
+        name: varlibdockercontainers
+      - hostPath:
+          path: /var/log
+          type: Directory
+        name: varlog
+      - name: elasticsearch-master-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
+    updateStrategy:
+      rollingUpdate:
+        maxUnavailable: 1
+      type: RollingUpdate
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
+  namespace: logging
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
+        image: docker.elastic.co/beats/filebeat:8.5.1@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -76,4 +67,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -97,43 +89,52 @@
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
+      automountServiceAccountToken: false
+    updateStrategy:
+      rollingUpdate:
+        maxUnavailable: 1
+      type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -26,4 +26,5 @@
     spec:
       affinity: {}
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -41,13 +42,7 @@
               fieldPath: spec.nodeName
         - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
+          value: /etc/secrets/elasticsearch-master-credentials/username
         - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
+          value: /etc/secrets/elasticsearch-master-credentials/password
         envFrom: []
         image: docker.elastic.co/beats/filebeat:8.5.1@sha256:<IMAGE_DIGEST>
@@ -96,5 +91,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /usr/share/filebeat/certs/
@@ -112,5 +107,10 @@
           name: varlog
           readOnly: true
+        - mountPath: /etc/secrets/elasticsearch-master-credentials
+          name: elasticsearch-master-credentials
+          readOnly: true
       nodeSelector: {}
+      securityContext:
+        runAsUser: 10000
       serviceAccountName: my-filebeat-filebeat
       terminationGracePeriodSeconds: 30
@@ -134,5 +134,7 @@
           path: /var/log
         name: varlog
-      automountServiceAccountToken: false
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
@@ -18,5 +18,5 @@
       annotations:
         configChecksum: 4b41884cef873b86e6e7772849426b067da247067ada7f5efa4437f1ab71e36
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: my-filebeat-filebeat
@@ -42,7 +42,13 @@
               fieldPath: spec.nodeName
         - name: ELASTICSEARCH_USERNAME
-          value: /etc/secrets/elasticsearch-master-credentials/username
+          valueFrom:
+            secretKeyRef:
+              name: elasticsearch-master-credentials
+              key: username
         - name: ELASTICSEARCH_PASSWORD
-          value: /etc/secrets/elasticsearch-master-credentials/password
+          valueFrom:
+            secretKeyRef:
+              name: elasticsearch-master-credentials
+              key: password
         envFrom: []
         image: docker.elastic.co/beats/filebeat:8.5.1@sha256:<IMAGE_DIGEST>
@@ -53,7 +59,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
+            - 'curl --fail 127.0.0.1:5066
 
               '
@@ -68,7 +72,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
+            - 'filebeat test output
 
               '
@@ -95,4 +97,5 @@
         - mountPath: /usr/share/filebeat/certs/
           name: elasticsearch-master-certs
+          readOnly: true
         - mountPath: /usr/share/filebeat/filebeat.yml
           name: filebeat-config
@@ -130,7 +133,9 @@
       - hostPath:
           path: /var/lib/docker/containers
+          type: Directory
         name: varlibdockercontainers
       - hostPath:
           path: /var/log
+          type: Directory
         name: varlog
       - name: elasticsearch-master-credentials
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -41,15 +41,24 @@
             fieldRef:
               fieldPath: spec.nodeName
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              name: elasticsearch-master-credentials
-              key: username
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: elasticsearch-master-credentials
-              key: password
         envFrom: []
+        volumeMounts:
+        - mountPath: /etc/secrets/elasticsearch-master-credentials
+          name: elasticsearch-master-credentials
+          readOnly: true
+        - mountPath: /usr/share/filebeat/certs/
+          name: elasticsearch-master-certs
+          readOnly: true
+        - mountPath: /usr/share/filebeat/filebeat.yml
+          name: filebeat-config
+          readOnly: true
+          subPath: filebeat.yml
+        - mountPath: /usr/share/filebeat/data
+          name: data
+        - mountPath: /var/lib/docker/containers
+          name: varlibdockercontainers
+          readOnly: true
+        - mountPath: /var/log
+          name: varlog
+          readOnly: true
         image: docker.elastic.co/beats/filebeat:8.5.1@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -59,7 +68,5 @@
             - sh
             - -c
-            - 'curl --fail 127.0.0.1:5066
-
-              '
+            - curl --fail 127.0.0.1:5066
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -72,7 +79,5 @@
             - sh
             - -c
-            - 'filebeat test output
-
-              '
+            - filebeat test output
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -94,23 +99,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /usr/share/filebeat/certs/
-          name: elasticsearch-master-certs
-          readOnly: true
-        - mountPath: /usr/share/filebeat/filebeat.yml
-          name: filebeat-config
-          readOnly: true
-          subPath: filebeat.yml
-        - mountPath: /usr/share/filebeat/data
-          name: data
-        - mountPath: /var/lib/docker/containers
-          name: varlibdockercontainers
-          readOnly: true
-        - mountPath: /var/log
-          name: varlog
-          readOnly: true
-        - mountPath: /etc/secrets/elasticsearch-master-credentials
-          name: elasticsearch-master-credentials
-          readOnly: true
       nodeSelector: {}
       securityContext:
```
</details>
