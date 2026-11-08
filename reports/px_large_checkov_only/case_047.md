# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 containers added/removed: $.spec.template.spec.containers.length, $.spec.template.spec.initContainers.length<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image (+1 more)<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2], $.spec.template.spec.initContainers[1].command[2] |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 19 | checkov 19 | False |
| 1 | 9 | checkov 9 | True |
| 2 | 6 | checkov 6 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[1].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,83 +2,38 @@
 kind: Job
 metadata:
-  name: my-stackstorm-ha-job-st2-apikey-load
-  labels:
-    app.kubernetes.io/name: st2
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
-    app.kubernetes.io/part-of: stackstorm
-    app.kubernetes.io/version: '3.8'
-    helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: post-install, post-upgrade, post-rollback
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '6'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: st2
+    app.kubernetes.io/part-of: stackstorm
+    app.kubernetes.io/version: '3.8'
+    helm.sh/chart: stackstorm-ha-1.1.0
+  name: my-stackstorm-ha-job-st2-apikey-load
+  namespace: my-namespace
 spec:
   template:
     metadata:
-      name: job-st2-apikey-load
+      annotations:
+        checksum/apikeys: 375aebb57809060b7c548e865fd1530ec32c547b217e0d27d7323b4f703f8d8e
+        checksum/urls: 6659a0917ed0fc1a3ec113543ad9a429ebc02ab0ab70992fa4640f0abe940920
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/urls: 6659a0917ed0fc1a3ec113543ad9a429ebc02ab0ab70992fa4640f0abe940920
-        checksum/apikeys: 375aebb57809060b7c548e865fd1530ec32c547b217e0d27d7323b4f703f8d8e
+      name: job-st2-apikey-load
     spec:
-      imagePullSecrets: null
-      initContainers:
-      - name: wait-for-db
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
-          \ ok;\n  do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\n\
-          done\n"
-      - name: wait-for-api
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready;\n \
-          \ do sleep 2;\ndone\n"
-      - name: generate-st2client-config
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
-        envFrom:
-        - configMapRef:
-            name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
-        volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        command:
-        - sh
-        - -ec
-        - 'cat <<EOT > /root/.st2/config
-
-          [credentials]
-
-          username = ${ST2_AUTH_USERNAME}
-
-          password = ${ST2_AUTH_PASSWORD}
-
-
-          EOT
-
-          '
+      automountServiceAccountToken: false
       containers:
-      - name: st2-apikey-load
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - st2
         - apikey
@@ -88,16 +43,173 @@
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: st2-apikey-load
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        - name: st2-apikeys-vol
-          mountPath: /etc/st2/apikeys.yaml
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /etc/st2/apikeys.yaml
+          name: st2-apikeys-vol
           subPath: apikeys.yaml
+      - command:
+        - sh
+        - -c
+        - 'cat <<EOT > /root/.st2/config
+
+          [credentials]
+
+          username = ${ST2_AUTH_USERNAME}
+
+          password = ${ST2_AUTH_PASSWORD}
+
+          EOT
+
+          '
+        envFrom:
+        - configMapRef:
+            name: my-stackstorm-ha-st2-urls
+        - secretRef:
+            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+      - command:
+        - sh
+        - -c
+        - 'cat <<EOT > /root/.st2/config
+
+          [credentials]
+
+          username = ${ST2_AUTH_USERNAME}
+
+          password = ${ST2_AUTH_PASSWORD}
+
+          EOT
+
+          '
+        env:
+        - name: ST2_AUTH_USERNAME
+          valueFrom:
+            secretKeyRef:
+              name: my-stackstorm-ha-st2-auth
+              key: username
+        - name: ST2_AUTH_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              name: my-stackstorm-ha-st2-auth
+              key: password
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+      imagePullSecrets: null
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
+          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        image: docker.io/library/busybox@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: wait-for-db
+        resources:
+          limits:
+            cpu: 100m
+            memory: 64Mi
+          requests:
+            cpu: 50m
+            memory: 32Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
+          2; done
+        image: docker.io/library/busybox@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: wait-for-api
+        resources:
+          limits:
+            cpu: 100m
+            memory: 64Mi
+          requests:
+            cpu: 50m
+            memory: 32Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: st2client-config-vol
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: st2client-config-vol
       - name: st2-apikeys-vol
         secret:
           secretName: my-stackstorm-ha-st2-apikeys
-      restartPolicy: OnFailure
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,71 +2,79 @@
 kind: Job
 metadata:
-  name: my-stackstorm-ha-job-st2-apikey-load
-  labels:
-    app.kubernetes.io/name: st2
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
-    app.kubernetes.io/part-of: stackstorm
-    app.kubernetes.io/version: '3.8'
-    helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: post-install, post-upgrade, post-rollback
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '6'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: st2
+    app.kubernetes.io/part-of: stackstorm
+    app.kubernetes.io/version: '3.8'
+    helm.sh/chart: stackstorm-ha-1.1.0
+  name: my-stackstorm-ha-job-st2-apikey-load
+  namespace: my-namespace
 spec:
   template:
     metadata:
-      name: job-st2-apikey-load
+      annotations:
+        checksum/apikeys: 375aebb57809060b7c548e865fd1530ec32c547b217e0d27d7323b4f703f8d8e
+        checksum/urls: 6659a0917ed0fc1a3ec113543ad9a429ebc02ab0ab70992fa4640f0abe940920
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/urls: 6659a0917ed0fc1a3ec113543ad9a429ebc02ab0ab70992fa4640f0abe940920
-        checksum/apikeys: 375aebb57809060b7c548e865fd1530ec32c547b217e0d27d7323b4f703f8d8e
+      name: job-st2-apikey-load
     spec:
-      imagePullSecrets: null
-      initContainers:
-      - name: wait-for-db
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
-          \ ok;\n  do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\n\
-          done\n"
-      - name: wait-for-api
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready;\n \
-          \ do sleep 2;\ndone\n"
-      - name: generate-st2client-config
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+      containers:
+      - command:
+        - st2
+        - apikey
+        - load
+        - /etc/st2/apikeys.yaml
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: st2-apikey-load
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        command:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /etc/st2/apikeys.yaml
+          name: st2-apikeys-vol
+          subPath: apikeys.yaml
+      - command:
         - sh
-        - -ec
+        - -c
         - 'cat <<EOT > /root/.st2/config
+
 
           [credentials]
 
+
           username = ${ST2_AUTH_USERNAME}
+
 
           password = ${ST2_AUTH_PASSWORD}
@@ -76,28 +84,69 @@
 
           '
-      containers:
-      - name: st2-apikey-load
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
-        command:
-        - st2
-        - apikey
-        - load
-        - /etc/st2/apikeys.yaml
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
+        - secretRef:
+            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        - name: st2-apikeys-vol
-          mountPath: /etc/st2/apikeys.yaml
-          subPath: apikeys.yaml
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+      imagePullSecrets: null
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
+          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        image: docker.io/library/busybox:1.28
+        imagePullPolicy: IfNotPresent
+        name: wait-for-db
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
+          2; done
+        image: docker.io/library/busybox:1.28
+        imagePullPolicy: IfNotPresent
+        name: wait-for-api
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      restartPolicy: OnFailure
       volumes:
-      - name: st2client-config-vol
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: st2client-config-vol
       - name: st2-apikeys-vol
         secret:
           secretName: my-stackstorm-ha-st2-apikeys
-      restartPolicy: OnFailure
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -33,4 +33,5 @@
       name: job-st2-apikey-load
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -46,10 +47,10 @@
         name: st2-apikey-load
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -59,5 +60,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.st2/
@@ -71,13 +72,9 @@
         - 'cat <<EOT > /root/.st2/config
 
-
           [credentials]
-
 
           username = ${ST2_AUTH_USERNAME}
 
-
           password = ${ST2_AUTH_PASSWORD}
-
 
           EOT
@@ -92,4 +89,11 @@
         imagePullPolicy: Always
         name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -99,5 +103,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.st2/
@@ -110,6 +114,6 @@
         - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
           ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        image: docker.io/library/busybox@sha256:<image-digest>
+        imagePullPolicy: Always
         name: wait-for-db
         securityContext:
@@ -120,5 +124,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       - command:
         - sh
@@ -126,6 +130,6 @@
         - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
           2; done
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        image: docker.io/library/busybox@sha256:<image-digest>
+        imagePullPolicy: Always
         name: wait-for-api
         securityContext:
@@ -136,6 +140,11 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - emptyDir:
@@ -145,8 +154,2 @@
         secret:
           secretName: my-stackstorm-ha-st2-apikeys
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -107,4 +107,50 @@
         - mountPath: /root/.st2/
           name: st2client-config-vol
+      - command:
+        - sh
+        - -c
+        - 'cat <<EOT > /root/.st2/config
+
+          [credentials]
+
+          username = ${ST2_AUTH_USERNAME}
+
+          password = ${ST2_AUTH_PASSWORD}
+
+          EOT
+
+          '
+        env:
+        - name: ST2_AUTH_USERNAME
+          valueFrom:
+            secretKeyRef:
+              name: my-stackstorm-ha-st2-auth
+              key: username
+        - name: ST2_AUTH_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              name: my-stackstorm-ha-st2-auth
+              key: password
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
       imagePullSecrets: null
       initContainers:
@@ -117,4 +163,11 @@
         imagePullPolicy: Always
         name: wait-for-db
+        resources:
+          limits:
+            cpu: 100m
+            memory: 64Mi
+          requests:
+            cpu: 50m
+            memory: 32Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -133,4 +186,11 @@
         imagePullPolicy: Always
         name: wait-for-api
+        resources:
+          limits:
+            cpu: 100m
+            memory: 64Mi
+          requests:
+            cpu: 50m
+            memory: 32Mi
         securityContext:
           allowPrivilegeEscalation: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -84,6 +84,19 @@
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
+        env:
+        - name: ST2_AUTH_USERNAME
+          valueFrom:
+            secretKeyRef:
+              key: username
+              name: my-stackstorm-ha-st2-auth
+        - name: ST2_AUTH_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              key: password
+              name: my-stackstorm-ha-st2-auth
+        volumeMounts:
+        - mountPath: /root/.st2/config
+          name: st2client-config-vol
+          subPath: config
         image: stackstorm/st2actionrunner@sha256:<image-digest>
         imagePullPolicy: Always
@@ -104,7 +117,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /root/.st2/
-          name: st2client-config-vol
       - command:
         - sh
@@ -125,11 +135,15 @@
           valueFrom:
             secretKeyRef:
-              name: my-stackstorm-ha-st2-auth
               key: username
+              name: my-stackstorm-ha-st2-auth
         - name: ST2_AUTH_PASSWORD
           valueFrom:
             secretKeyRef:
-              name: my-stackstorm-ha-st2-auth
               key: password
+              name: my-stackstorm-ha-st2-auth
+        volumeMounts:
+        - mountPath: /root/.st2/config
+          name: st2client-config-vol
+          subPath: config
         image: stackstorm/st2actionrunner@sha256:<image-digest>
         imagePullPolicy: Always
@@ -150,7 +164,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /root/.st2/
-          name: st2client-config-vol
       imagePullSecrets: null
       initContainers:
```
</details>
