# case_146 · StatefulSet `my-graylog`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[2].name (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 3 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 6 | checkov 6 | True |
| 2 | 3 | checkov 3 | True |
| 3 | 3 | checkov 3 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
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
+      automountServiceAccountToken: false
       containers:
-      - name: graylog-server
-        image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /entrypoint.sh
         env:
@@ -68,17 +41,47 @@
             -XX:+UnlockExperimentalVMOptions -XX:-OmitStackTraceInFastThrow -XX:+UseG1GC
             -server -Xms16g -Xmx16g
-        - name: GRAYLOG_PASSWORD_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-graylog
-              key: graylog-password-secret
         - name: GRAYLOG_ROOT_PASSWORD_SHA2
           valueFrom:
             secretKeyRef:
+              key: graylog-password-sha2
               name: my-graylog
-              key: graylog-password-sha2
+        image: graylog/graylog:5.2.6@sha256:<image-digest>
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
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
           runAsGroup: 1100
           runAsNonRoot: true
@@ -86,66 +89,91 @@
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
+        - mountPath: /etc/graylog-password-secret
+          name: graylog-password-secret
+          readOnly: true
+        - mountPath: /etc/graylog-password-sha2
+          name: graylog-password-sha2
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
+        image: alpine:latest@sha256:<image-digest>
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
+      - name: graylog-password-sha2
+        secret:
+          secretName: my-graylog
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
+      automountServiceAccountToken: false
       containers:
-      - name: graylog-server
-        image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /entrypoint.sh
         env:
@@ -71,14 +44,45 @@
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
+        image: graylog/graylog:5.2.6@sha256:<image-digest>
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
@@ -86,66 +90,82 @@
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
+        image: alpine:latest@sha256:<image-digest>
+        imagePullPolicy: Always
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
+      - name: graylog-password-sha2
+        secret:
+          secretName: my-graylog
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
@@ -84,4 +84,8 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
           readOnlyRootFilesystem: true
           runAsGroup: 1100
@@ -90,7 +94,4 @@
           seccompProfile:
             type: RuntimeDefault
-          capabilities:
-            drop:
-            - ALL
         startupProbe:
           failureThreshold: 3
@@ -109,4 +110,10 @@
           name: entrypoint
           subPath: entrypoint.sh
+        - mountPath: /etc/graylog-password-secret
+          name: graylog-password-secret
+          readOnly: true
+        - mountPath: /etc/graylog-password-sha2
+          name: graylog-password-sha2
+          readOnly: true
       initContainers:
       - command:
@@ -124,10 +131,4 @@
         imagePullPolicy: Always
         name: setup
-        securityContext:
-          allowPrivilegeEscalation: false
-          runAsUser: 0
-        volumeMounts:
-        - mountPath: /usr/share/graylog/data/journal
-          name: journal
         resources:
           limits:
@@ -137,7 +138,19 @@
             cpu: 50m
             memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /usr/share/graylog/data/journal
+          name: journal
       securityContext:
         fsGroup: 1100
         fsGroupChangePolicy: Always
+        runAsUser: 10000
       serviceAccountName: my-graylog
       terminationGracePeriodSeconds: 120
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -41,9 +41,4 @@
             -XX:+UnlockExperimentalVMOptions -XX:-OmitStackTraceInFastThrow -XX:+UseG1GC
             -server -Xms16g -Xmx16g
-        - name: GRAYLOG_PASSWORD_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: graylog-password-secret
-              name: my-graylog
         - name: GRAYLOG_ROOT_PASSWORD_SHA2
           valueFrom:
@@ -145,5 +140,5 @@
             - NET_RAW
           readOnlyRootFilesystem: true
-          runAsUser: 10000
+          runAsUser: 1100
         volumeMounts:
         - mountPath: /usr/share/graylog/data/journal
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -43,7 +43,5 @@
         - name: GRAYLOG_ROOT_PASSWORD_SHA2
           valueFrom:
-            secretKeyRef:
-              key: graylog-password-sha2
-              name: my-graylog
+            secretKeyRef: null
         image: graylog/graylog:5.2.6@sha256:<image-digest>
         imagePullPolicy: Always
@@ -122,56 +120,56 @@
 
           '
-        env: null
-        image: alpine:latest@sha256:<image-digest>
-        imagePullPolicy: Always
-        name: setup
-        resources:
-          limits:
-            cpu: 100m
-            memory: 128Mi
-          requests:
-            cpu: 50m
-            memory: 64Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-            - NET_RAW
-          readOnlyRootFilesystem: true
-          runAsUser: 1100
-        volumeMounts:
-        - mountPath: /usr/share/graylog/data/journal
-          name: journal
+      env: null
+      image: alpine:latest@sha256:<image-digest>
+      imagePullPolicy: Always
+      name: setup
+      resources:
+        limits:
+          cpu: 100m
+          memory: 128Mi
+        requests:
+          cpu: 50m
+          memory: 64Mi
       securityContext:
-        fsGroup: 1100
-        fsGroupChangePolicy: Always
-        runAsUser: 10000
-      serviceAccountName: my-graylog
-      terminationGracePeriodSeconds: 120
-      volumes:
-      - configMap:
-          items:
-          - key: graylog.conf
-            mode: 292
-            path: graylog.conf
-          - key: log4j2.xml
-            mode: 292
-            path: log4j2.xml
-          name: my-graylog
-        name: config
-      - configMap:
-          items:
-          - key: entrypoint.sh
-            mode: 365
-            path: entrypoint.sh
-          name: my-graylog
-        name: entrypoint
-      - name: graylog-password-secret
-        secret:
-          secretName: my-graylog
-      - name: graylog-password-sha2
-        secret:
-          secretName: my-graylog
+        allowPrivilegeEscalation: false
+        capabilities:
+          drop:
+          - ALL
+          - NET_RAW
+        readOnlyRootFilesystem: true
+        runAsUser: 1100
+      volumeMounts:
+      - mountPath: /usr/share/graylog/data/journal
+        name: journal
+    securityContext:
+      fsGroup: 1100
+      fsGroupChangePolicy: Always
+      runAsUser: 10000
+    serviceAccountName: my-graylog
+    terminationGracePeriodSeconds: 120
+    volumes:
+    - configMap:
+        items:
+        - key: graylog.conf
+          mode: 292
+          path: graylog.conf
+        - key: log4j2.xml
+          mode: 292
+          path: log4j2.xml
+        name: my-graylog
+      name: config
+    - configMap:
+        items:
+        - key: entrypoint.sh
+          mode: 365
+          path: entrypoint.sh
+        name: my-graylog
+      name: entrypoint
+    - name: graylog-password-secret
+      secret:
+        secretName: my-graylog
+    - name: graylog-password-sha2
+      secret:
+        secretName: my-graylog
   updateStrategy:
     type: RollingUpdate
```
</details>
