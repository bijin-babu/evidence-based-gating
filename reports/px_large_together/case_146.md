# case_146 · StatefulSet `my-graylog`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[2].readOnly<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 3 |
| kics | 22 | 9 |
| kubescape | 17 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 55 | checkov 16, kics 22, kubescape 17 | False |
| 1 | 35 | checkov 9, kics 15, kubescape 11 | True |
| 2 | 22 | checkov 3, kics 9, kubescape 10 | True |
| 3 | 23 | checkov 3, kics 9, kubescape 11 | True |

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
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.localhostProfile` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.type` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts[2].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,60 +2,33 @@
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
+  namespace: graylog-namespace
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
+      automountServiceAccountToken: false
       containers:
-      - name: graylog-server
-        image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /entrypoint.sh
         env:
@@ -71,37 +44,15 @@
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
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: false
-          runAsGroup: 1100
-          runAsNonRoot: true
-          runAsUser: 1100
-          seccompProfile:
-            type: RuntimeDefault
-        ports:
-        - containerPort: 9000
-          name: graylog
-        resources:
-          limits:
-            cpu: '1'
-          requests:
-            cpu: 200m
-            memory: 512Mi
-        startupProbe:
-          httpGet:
-            path: /api/system/lbstatus
-            port: 9000
-          periodSeconds: 60
+        image: graylog/graylog@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
           failureThreshold: 3
-          successThreshold: 1
-          timeoutSeconds: 5
-        livenessProbe:
           httpGet:
             path: /api/system/lbstatus
@@ -109,8 +60,12 @@
           initialDelaySeconds: 0
           periodSeconds: 30
-          failureThreshold: 3
           successThreshold: 1
           timeoutSeconds: 5
+        name: graylog-server
+        ports:
+        - containerPort: 9000
+          name: graylog
         readinessProbe:
+          failureThreshold: 3
           httpGet:
             path: /api/system/lbstatus
@@ -118,34 +73,114 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: '1'
+            memory: 16Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsGroup: 1100
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: Localhost
+            localhostProfile: profiles/default.json
+        startupProbe:
           failureThreshold: 3
+          httpGet:
+            path: /api/system/lbstatus
+            port: 9000
+          periodSeconds: 60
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
+          readOnly: true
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
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsUser: 1100
+        volumeMounts:
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
+      securityContext:
+        fsGroup: 1100
+        fsGroupChangePolicy: Always
+        runAsUser: 10000
+      serviceAccountName: my-graylog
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
+      - name: graylog-password-secret
+        secret:
+          secretName: my-graylog
+          items:
+          - key: graylog-password-secret
+            path: graylog-password-secret
+      - name: graylog-password-sha2
+        secret:
+          secretName: my-graylog
+          items:
+          - key: graylog-password-sha2
+            path: graylog-password-sha2
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: graylog-namespace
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
+        image: alpine:latest
+        imagePullPolicy: IfNotPresent
+        name: setup
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsUser: 0
+        volumeMounts:
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+      securityContext:
+        fsGroup: 1100
+        fsGroupChangePolicy: Always
+        runAsUser: 1000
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,4 +28,5 @@
         helm.sh/chart: graylog-2.3.9
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -83,4 +84,8 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
           readOnlyRootFilesystem: true
           runAsGroup: 1100
@@ -89,7 +94,4 @@
           seccompProfile:
             type: RuntimeDefault
-          capabilities:
-            drop:
-            - ALL
         startupProbe:
           failureThreshold: 3
@@ -120,13 +122,7 @@
           '
         env: null
-        image: alpine:latest
-        imagePullPolicy: IfNotPresent
+        image: alpine@sha256:<image-digest>
+        imagePullPolicy: Always
         name: setup
-        securityContext:
-          allowPrivilegeEscalation: false
-          runAsUser: 0
-        volumeMounts:
-        - mountPath: /usr/share/graylog/data/journal
-          name: journal
         resources:
           limits:
@@ -136,10 +132,20 @@
             cpu: 50m
             memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsUser: 1100
+        volumeMounts:
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
       securityContext:
         fsGroup: 1100
         fsGroupChangePolicy: Always
-        runAsUser: 1000
+        runAsUser: 10000
       serviceAccountName: my-graylog
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 120
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -91,7 +91,8 @@
           runAsGroup: 1100
           runAsNonRoot: true
-          runAsUser: 1100
+          runAsUser: 10000
           seccompProfile:
-            type: RuntimeDefault
+            type: Localhost
+            localhostProfile: profiles/default.json
         startupProbe:
           failureThreshold: 3
@@ -110,4 +111,5 @@
           name: entrypoint
           subPath: entrypoint.sh
+          readOnly: true
       initContainers:
       - command:
@@ -167,4 +169,16 @@
           name: my-graylog
         name: entrypoint
+      - name: graylog-password-secret
+        secret:
+          secretName: my-graylog
+          items:
+          - key: graylog-password-secret
+            path: graylog-password-secret
+      - name: graylog-password-sha2
+        secret:
+          secretName: my-graylog
+          items:
+          - key: graylog-password-sha2
+            path: graylog-password-sha2
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -10,4 +10,6 @@
   name: my-graylog
   namespace: graylog-namespace
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   replicas: 1
@@ -20,5 +22,6 @@
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-graylog
@@ -42,13 +45,7 @@
             -server -Xms16g -Xmx16g
         - name: GRAYLOG_PASSWORD_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: graylog-password-secret
-              name: my-graylog
+          value: /etc/secrets/graylog-password-secret
         - name: GRAYLOG_ROOT_PASSWORD_SHA2
-          valueFrom:
-            secretKeyRef:
-              key: graylog-password-sha2
-              name: my-graylog
+          value: /etc/secrets/graylog-password-sha2
         image: graylog/graylog@sha256:<image-digest>
         imagePullPolicy: Always
@@ -93,6 +90,5 @@
           runAsUser: 10000
           seccompProfile:
-            type: Localhost
-            localhostProfile: profiles/default.json
+            type: RuntimeDefault
         startupProbe:
           failureThreshold: 3
@@ -110,5 +106,11 @@
         - mountPath: /entrypoint.sh
           name: entrypoint
+          readOnly: true
           subPath: entrypoint.sh
+        - mountPath: /etc/secrets/graylog-password-secret
+          name: graylog-password-secret
+          readOnly: true
+        - mountPath: /etc/secrets/graylog-password-sha2
+          name: graylog-password-sha2
           readOnly: true
       initContainers:
@@ -116,12 +118,7 @@
         - /bin/sh
         - -c
-        - 'rm -rf /usr/share/graylog/data/journal/lost+found
-
-          GRAYLOG_HOME=/usr/share/graylog
-
-          chown -R 1100:1100 ${GRAYLOG_HOME}/data/
-
-          '
-        env: null
+        - 'rm -rf /usr/share/graylog/data/journal/lost+found GRAYLOG_HOME=/usr/share/graylog
+          chown -R 1100:1100 ${GRAYLOG_HOME}/data/ '
+        env: []
         image: alpine@sha256:<image-digest>
         imagePullPolicy: Always
@@ -171,14 +168,14 @@
       - name: graylog-password-secret
         secret:
-          secretName: my-graylog
           items:
           - key: graylog-password-secret
             path: graylog-password-secret
+          secretName: my-graylog
       - name: graylog-password-sha2
         secret:
-          secretName: my-graylog
           items:
           - key: graylog-password-sha2
             path: graylog-password-sha2
+          secretName: my-graylog
   updateStrategy:
     type: RollingUpdate
```
</details>
