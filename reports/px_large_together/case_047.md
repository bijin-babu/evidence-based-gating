# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image (+2 more)<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2], $.spec.template.spec.initContainers[1].command[2] (+1 more)<br>P1 environment variables changed/removed: $.spec.template.spec.initContainers[2].env, $.spec.template.spec.initContainers[2].envFrom |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 3 |
| kics | 20 | 6 |
| kubescape | 24 | 12 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 19, kics 20, kubescape 24 | False |
| 1 | 35 | checkov 10, kics 13, kubescape 12 | True |
| 2 | 21 | checkov 3, kics 6, kubescape 12 | True |
| 3 | 21 | checkov 3, kics 6, kubescape 12 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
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
| `$.spec.template.spec.initContainers[2].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[2].resources` | security setting |
| `$.spec.template.spec.initContainers[2].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,64 +2,117 @@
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
+      automountServiceAccountToken: false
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
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: st2-apikey-load
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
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
-        command:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /etc/st2/apikeys.yaml
+          name: st2-apikeys-vol
+          subPath: apikeys.yaml
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
+          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        image: docker.io/library/busybox@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: wait-for-db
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
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
+          2; done
+        image: docker.io/library/busybox@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: wait-for-api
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
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      - command:
         - sh
         - -ec
@@ -72,32 +125,48 @@
           password = ${ST2_AUTH_PASSWORD}
 
-
           EOT
 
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
-        envFrom:
-        - configMapRef:
-            name: my-stackstorm-ha-st2-urls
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
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 200m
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
-          subPath: apikeys.yaml
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+      restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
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
@@ -2,64 +2,102 @@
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
+      automountServiceAccountToken: false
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
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: st2-apikey-load
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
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
+      - command:
         - sh
         - -ec
@@ -72,32 +110,35 @@
           password = ${ST2_AUTH_PASSWORD}
 
-
           EOT
 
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
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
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
+      restartPolicy: OnFailure
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -6,4 +6,5 @@
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '6'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: backend
@@ -59,5 +60,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.st2/
@@ -72,7 +73,14 @@
         - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
           ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        image: docker.io/library/busybox@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         name: wait-for-db
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -82,5 +90,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       - command:
         - sh
@@ -88,7 +96,14 @@
         - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
           2; done
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        image: docker.io/library/busybox@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         name: wait-for-api
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -98,5 +113,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       - command:
         - sh
@@ -113,12 +128,25 @@
 
           '
-        envFrom:
-        - configMapRef:
-            name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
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
         image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
         name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -128,5 +156,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.st2/
@@ -134,6 +162,6 @@
       restartPolicy: OnFailure
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
       volumes:
       - emptyDir:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -132,11 +132,11 @@
           valueFrom:
             secretKeyRef:
+              key: username
               name: my-stackstorm-ha-st2-auth
-              key: username
         - name: ST2_AUTH_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: password
               name: my-stackstorm-ha-st2-auth
-              key: password
         image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
```
</details>
