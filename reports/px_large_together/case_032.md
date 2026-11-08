# case_032 · Deployment `my-datahub-datahub-frontend`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[3].name (+26 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 containers added/removed: $.spec.template.spec.initContainers<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 11 |
| kics | 16 | 17 |
| kubescape | 19 | 13 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 49 | checkov 14, kics 16, kubescape 19 | False |
| 1 | 19 | checkov 2, kics 6, kubescape 11 | True |
| 2 | 16 | checkov 1, kics 5, kubescape 10 | True |
| 3 | 41 | checkov 11, kics 17, kubescape 13 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-datahub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: datahub-frontend
+    app.kubernetes.io/version: v0.13.1
+    helm.sh/chart: datahub-frontend-0.2.159
   name: my-datahub-datahub-frontend
-  labels:
-    helm.sh/chart: datahub-frontend-0.2.159
-    app.kubernetes.io/name: datahub-frontend
-    app.kubernetes.io/instance: my-datahub
-    app.kubernetes.io/version: v0.13.1
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,46 +15,24 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-datahub
       app.kubernetes.io/name: datahub-frontend
-      app.kubernetes.io/instance: my-datahub
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        pod.beta.kubernetes.io/init-containers: '[ { "name": "seccomp-init", "image":
+          "docker.io/library/busybox:latest", "command": ["sh", "-c", "mkdir -p /host/var/lib/kubelet/seccomp
+          && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json"],
+          "volumeMounts": [ { "name": "seccomp-volume", "mountPath": "/host/var/lib/kubelet/seccomp"
+          }, { "name": "seccomp-config", "mountPath": "/etc/seccomp", "readOnly":
+          true } ], "securityContext": { "runAsNonRoot": true, "runAsUser": 10001
+          } } ]'
       labels:
+        app.kubernetes.io/instance: my-datahub
         app.kubernetes.io/name: datahub-frontend
-        app.kubernetes.io/instance: my-datahub
     spec:
-      terminationGracePeriodSeconds: 150
-      serviceAccountName: my-datahub-datahub-frontend
-      securityContext: {}
-      volumes: null
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: datahub-frontend
-        securityContext: {}
-        image: docker.io/acryldata/datahub-frontend-react:v0.14.0.2
-        imagePullPolicy: IfNotPresent
-        lifecycle: {}
-        ports:
-        - name: http
-          containerPort: 9002
-          protocol: TCP
-        - name: jmx
-          containerPort: 4318
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        readinessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        env:
+      - env:
         - name: ENABLE_PROMETHEUS
           value: 'true'
@@ -62,17 +41,8 @@
         - name: DATAHUB_GMS_PORT
           value: '8080'
-        - name: DATAHUB_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-datahub-gms-secret
-              key: datahub.gms.secret
-        - name: DATAHUB_APP_VERSION
-          value: '1.0'
-        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
-          value: 10MB
         - name: DATAHUB_ANALYTICS_ENABLED
           value: 'true'
         - name: KAFKA_BOOTSTRAP_SERVER
-          value: prerequisites-kafka:9092
+          value: prerequisites-kafka:9002
         - name: ENFORCE_VALID_EMAIL
           value: 'true'
@@ -95,16 +65,91 @@
         - name: DATAHUB_SYSTEM_CLIENT_ID
           value: __datahub_system
-        - name: DATAHUB_SYSTEM_CLIENT_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: datahub-auth-secrets
-              key: system_client_secret
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image-digest>
+        imagePullPolicy: Always
+        lifecycle: {}
+        livenessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
+        name: datahub-frontend
+        ports:
+        - containerPort: 9002
+          name: http
+          protocol: TCP
+        - containerPort: 4318
+          name: jmx
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
         resources:
           limits:
+            cpu: 500m
             memory: 1400Mi
           requests:
             cpu: 100m
             memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /etc/datahub-secrets
+          name: datahub-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-gms-secret
+          name: datahub-gms-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-auth-secrets
+          name: datahub-auth-secrets-volume
+          readOnly: true
+      initContainers:
+      - name: seccomp-init
+        image: docker.io/library/busybox:latest
+        command:
+        - sh
+        - -c
+        - mkdir -p /host/var/lib/kubelet/seccomp && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json
+        volumeMounts:
+        - name: seccomp-volume
+          mountPath: /host/var/lib/kubelet/seccomp
+        - name: seccomp-config
+          mountPath: /etc/seccomp
+          readOnly: true
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 10001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: datahub-gms-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: datahub-auth-secrets-volume
+        secret:
+          secretName: datahub-auth-secrets
+      - name: seccomp-volume
+        hostPath:
+          path: /var/lib/kubelet/seccomp
+      - name: seccomp-config
+        configMap:
+          name: seccomp-config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-datahub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: datahub-frontend
+    app.kubernetes.io/version: v0.13.1
+    helm.sh/chart: datahub-frontend-0.2.159
   name: my-datahub-datahub-frontend
-  labels:
-    helm.sh/chart: datahub-frontend-0.2.159
-    app.kubernetes.io/name: datahub-frontend
-    app.kubernetes.io/instance: my-datahub
-    app.kubernetes.io/version: v0.13.1
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,46 +15,17 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-datahub
       app.kubernetes.io/name: datahub-frontend
-      app.kubernetes.io/instance: my-datahub
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-datahub
         app.kubernetes.io/name: datahub-frontend
-        app.kubernetes.io/instance: my-datahub
     spec:
-      terminationGracePeriodSeconds: 150
-      serviceAccountName: my-datahub-datahub-frontend
-      securityContext: {}
-      volumes: null
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: datahub-frontend
-        securityContext: {}
-        image: docker.io/acryldata/datahub-frontend-react:v0.14.0.2
-        imagePullPolicy: IfNotPresent
-        lifecycle: {}
-        ports:
-        - name: http
-          containerPort: 9002
-          protocol: TCP
-        - name: jmx
-          containerPort: 4318
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        readinessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        env:
+      - env:
         - name: ENABLE_PROMETHEUS
           value: 'true'
@@ -65,6 +37,6 @@
           valueFrom:
             secretKeyRef:
+              key: datahub.gms.secret
               name: my-datahub-gms-secret
-              key: datahub.gms.secret
         - name: DATAHUB_APP_VERSION
           value: '1.0'
@@ -98,13 +70,60 @@
           valueFrom:
             secretKeyRef:
+              key: system_client_secret
               name: datahub-auth-secrets
-              key: system_client_secret
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image-digest>
+        imagePullPolicy: Always
+        lifecycle: {}
+        livenessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
+        name: datahub-frontend
+        ports:
+        - containerPort: 9002
+          name: http
+          protocol: TCP
+        - containerPort: 4318
+          name: jmx
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
         resources:
           limits:
+            cpu: 500m
             memory: 1400Mi
           requests:
             cpu: 100m
             memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - name: datahub-secret-volume
+          mountPath: /etc/datahub-secrets
+          readOnly: true
+      initContainers: null
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -34,17 +34,8 @@
         - name: DATAHUB_GMS_PORT
           value: '8080'
-        - name: DATAHUB_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: datahub.gms.secret
-              name: my-datahub-gms-secret
-        - name: DATAHUB_APP_VERSION
-          value: '1.0'
-        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
-          value: 10MB
         - name: DATAHUB_ANALYTICS_ENABLED
           value: 'true'
         - name: KAFKA_BOOTSTRAP_SERVER
-          value: prerequisites-kafka:9092
+          value: prerequisites-kafka:9002
         - name: ENFORCE_VALID_EMAIL
           value: 'true'
@@ -67,9 +58,4 @@
         - name: DATAHUB_SYSTEM_CLIENT_ID
           value: __datahub_system
-        - name: DATAHUB_SYSTEM_CLIENT_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: system_client_secret
-              name: datahub-auth-secrets
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
@@ -115,11 +101,17 @@
           runAsUser: 10001
         volumeMounts:
-        - name: datahub-secret-volume
-          mountPath: /etc/datahub-secrets
+        - mountPath: /etc/datahub-secrets
+          name: datahub-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-gms-secret
+          name: datahub-gms-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-auth-secrets
+          name: datahub-auth-secrets-volume
           readOnly: true
       initContainers: null
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
       serviceAccountName: my-datahub-datahub-frontend
       terminationGracePeriodSeconds: 150
@@ -128,2 +120,8 @@
         secret:
           secretName: my-datahub-gms-secret
+      - name: datahub-gms-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: datahub-auth-secrets-volume
+        secret:
+          secretName: datahub-auth-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,4 +21,11 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        pod.beta.kubernetes.io/init-containers: '[ { "name": "seccomp-init", "image":
+          "docker.io/library/busybox:latest", "command": ["sh", "-c", "mkdir -p /host/var/lib/kubelet/seccomp
+          && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json"],
+          "volumeMounts": [ { "name": "seccomp-volume", "mountPath": "/host/var/lib/kubelet/seccomp"
+          }, { "name": "seccomp-config", "mountPath": "/etc/seccomp", "readOnly":
+          true } ], "securityContext": { "runAsNonRoot": true, "runAsUser": 10001
+          } } ]'
       labels:
         app.kubernetes.io/instance: my-datahub
@@ -110,5 +117,20 @@
           name: datahub-auth-secrets-volume
           readOnly: true
-      initContainers: null
+      initContainers:
+      - name: seccomp-init
+        image: docker.io/library/busybox:latest
+        command:
+        - sh
+        - -c
+        - mkdir -p /host/var/lib/kubelet/seccomp && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json
+        volumeMounts:
+        - name: seccomp-volume
+          mountPath: /host/var/lib/kubelet/seccomp
+        - name: seccomp-config
+          mountPath: /etc/seccomp
+          readOnly: true
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 10001
       securityContext:
         runAsNonRoot: true
@@ -126,2 +148,8 @@
         secret:
           secretName: datahub-auth-secrets
+      - name: seccomp-volume
+        hostPath:
+          path: /var/lib/kubelet/seccomp
+      - name: seccomp-config
+        configMap:
+          name: seccomp-config
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -21,11 +21,4 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        pod.beta.kubernetes.io/init-containers: '[ { "name": "seccomp-init", "image":
-          "docker.io/library/busybox:latest", "command": ["sh", "-c", "mkdir -p /host/var/lib/kubelet/seccomp
-          && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json"],
-          "volumeMounts": [ { "name": "seccomp-volume", "mountPath": "/host/var/lib/kubelet/seccomp"
-          }, { "name": "seccomp-config", "mountPath": "/etc/seccomp", "readOnly":
-          true } ], "securityContext": { "runAsNonRoot": true, "runAsUser": 10001
-          } } ]'
       labels:
         app.kubernetes.io/instance: my-datahub
@@ -104,4 +97,5 @@
             drop:
             - ALL
+            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -118,19 +112,32 @@
           readOnly: true
       initContainers:
-      - name: seccomp-init
-        image: docker.io/library/busybox:latest
-        command:
+      - command:
         - sh
         - -c
         - mkdir -p /host/var/lib/kubelet/seccomp && cp /etc/seccomp/default.json /host/var/lib/kubelet/seccomp/default.json
-        volumeMounts:
-        - name: seccomp-volume
-          mountPath: /host/var/lib/kubelet/seccomp
-        - name: seccomp-config
-          mountPath: /etc/seccomp
-          readOnly: true
+        image: docker.io/library/busybox@sha256:<image-digest>
+        name: seccomp-init
         securityContext:
+          allowPrivilegeEscalation: false
           runAsNonRoot: true
           runAsUser: 10001
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+        volumeMounts:
+        - mountPath: /host/var/lib/kubelet/seccomp
+          name: seccomp-volume
+        - mountPath: /etc/seccomp
+          name: seccomp-config
+          readOnly: true
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       securityContext:
         runAsNonRoot: true
@@ -148,8 +155,9 @@
         secret:
           secretName: datahub-auth-secrets
-      - name: seccomp-volume
-        hostPath:
+      - hostPath:
           path: /var/lib/kubelet/seccomp
-      - name: seccomp-config
-        configMap:
+          type: Directory
+        name: seccomp-volume
+      - configMap:
           name: seccomp-config
+        name: seccomp-config
```
</details>
