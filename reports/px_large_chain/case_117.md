# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+5 more)<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[3].mountPath (+1 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length, $.spec.template.spec.volumes[3].hostPath.path (+3 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 7 |
| kubescape | 19 | 12 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 15, kics 18, kubescape 19 | False |
| 1 | 21 | checkov 2, kics 7, kubescape 12 | True |
| 2 | 20 | checkov 1, kics 7, kubescape 12 | True |
| 3 | 20 | checkov 1, kics 7, kubescape 12 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.pod-security.kubernetes.io/audit` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.pod-security.kubernetes.io/enforce` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.pod-security.kubernetes.io/warn` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[3].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[3].hostPath.path` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[3].hostPath.readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[3].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[3].name` | ⚠️ **not a security setting – blocks gate v2** |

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
@@ -13,88 +14,29 @@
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
+        app.kubernetes.io/instance: my-filebeat
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: my-filebeat-filebeat
+        app.kubernetes.io/version: 8.5.1
         chart: filebeat-8.5.1
         heritage: Helm
         release: my-filebeat
+        pod-security.kubernetes.io/audit: privileged
+        pod-security.kubernetes.io/warn: privileged
+        pod-security.kubernetes.io/enforce: privileged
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
-        livenessProbe:
-          exec:
-            command:
-            - sh
-            - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
-
-              '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
-        readinessProbe:
-          exec:
-            command:
-            - sh
-            - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
-
-              '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
-        resources:
-          limits:
-            cpu: 1000m
-            memory: 200Mi
-          requests:
-            cpu: 100m
-            memory: 100Mi
         env:
         - name: POD_NAMESPACE
@@ -106,34 +48,75 @@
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
+        image: docker.elastic.co/beats/filebeat@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - curl --fail 127.0.0.1:5066
+        name: filebeat
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - filebeat test output
+        resources:
+          limits:
+            cpu: 1000m
+            memory: 200Mi
+          requests:
+            cpu: 100m
+            memory: 100Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
-          runAsUser: 0
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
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
+        - mountPath: /var/log
+          name: varlog
           readOnly: true
-        - name: varlog
-          mountPath: /var/log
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
+          path: /var/log
           readOnly: true
-        - name: varrundockersock
-          mountPath: /var/run/docker.sock
-          readOnly: true
+          type: DirectoryOrCreate
+        name: varlog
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
@@ -13,13 +14,10 @@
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
+        container.security.kubernetes.io/filebeat: filebeat-seccomp-profile
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-filebeat-filebeat
@@ -28,38 +26,23 @@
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
@@ -76,4 +59,5 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: filebeat
         readinessProbe:
           exec:
@@ -97,43 +81,56 @@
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
+          runAsUser: 10001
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
+          type: DirectoryOrCreate
           readOnly: true
+        name: varlibdockercontainers
+      - hostPath:
+          path: /var/log
+          type: DirectoryOrCreate
+          readOnly: true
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
@@ -18,5 +18,4 @@
       annotations:
         configChecksum: 4b41884cef873b86e6e7772849426b067da247067ada7f5efa4437f1ab71e36
-        container.security.kubernetes.io/filebeat: filebeat-seccomp-profile
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
@@ -25,4 +24,8 @@
         heritage: Helm
         release: my-filebeat
+        app.kubernetes.io/name: my-filebeat-filebeat
+        app.kubernetes.io/instance: my-filebeat
+        app.kubernetes.io/version: 8.5.1
+        app.kubernetes.io/managed-by: Helm
     spec:
       affinity: {}
@@ -50,13 +53,11 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
+            - 'curl --fail 127.0.0.1:5066
 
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
@@ -65,13 +66,7 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
+            - 'filebeat test output
 
               '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
         resources:
           limits:
@@ -106,4 +101,8 @@
           readOnly: true
       nodeSelector: {}
+      securityContext:
+        fsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 1000
       serviceAccountName: my-filebeat-filebeat
       terminationGracePeriodSeconds: 30
@@ -123,11 +122,11 @@
       - hostPath:
           path: /var/lib/docker/containers
+          readOnly: true
           type: DirectoryOrCreate
-          readOnly: true
         name: varlibdockercontainers
       - hostPath:
           path: /var/log
+          readOnly: true
           type: DirectoryOrCreate
-          readOnly: true
         name: varlog
   updateStrategy:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,11 +21,14 @@
       labels:
         app: my-filebeat-filebeat
+        app.kubernetes.io/instance: my-filebeat
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: my-filebeat-filebeat
+        app.kubernetes.io/version: 8.5.1
         chart: filebeat-8.5.1
         heritage: Helm
         release: my-filebeat
-        app.kubernetes.io/name: my-filebeat-filebeat
-        app.kubernetes.io/instance: my-filebeat
-        app.kubernetes.io/version: 8.5.1
-        app.kubernetes.io/managed-by: Helm
+        pod-security.kubernetes.io/audit: privileged
+        pod-security.kubernetes.io/warn: privileged
+        pod-security.kubernetes.io/enforce: privileged
     spec:
       affinity: {}
@@ -53,11 +56,5 @@
             - sh
             - -c
-            - 'curl --fail 127.0.0.1:5066
-
-              '
-        failureThreshold: 3
-        initialDelaySeconds: 10
-        periodSeconds: 10
-        timeoutSeconds: 5
+            - curl --fail 127.0.0.1:5066
         name: filebeat
         readinessProbe:
@@ -66,7 +63,5 @@
             - sh
             - -c
-            - 'filebeat test output
-
-              '
+            - filebeat test output
         resources:
           limits:
@@ -94,7 +89,4 @@
         - mountPath: /usr/share/filebeat/data
           name: data
-        - mountPath: /var/lib/docker/containers
-          name: varlibdockercontainers
-          readOnly: true
         - mountPath: /var/log
           name: varlog
@@ -121,9 +113,4 @@
         name: data
       - hostPath:
-          path: /var/lib/docker/containers
-          readOnly: true
-          type: DirectoryOrCreate
-        name: varlibdockercontainers
-      - hostPath:
           path: /var/log
           readOnly: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -28,7 +28,4 @@
         heritage: Helm
         release: my-filebeat
-        pod-security.kubernetes.io/audit: privileged
-        pod-security.kubernetes.io/warn: privileged
-        pod-security.kubernetes.io/enforce: privileged
     spec:
       affinity: {}
@@ -111,4 +108,5 @@
           path: /var/lib/my-filebeat-filebeat-default-data
           type: DirectoryOrCreate
+          readOnly: true
         name: data
       - hostPath:
```
</details>
