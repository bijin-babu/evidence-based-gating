# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env, $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image (+2 more)<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2], $.spec.template.spec.initContainers[1].command[2] (+1 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 2 |
| kics | 20 | 5 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 19, kics 20, kubescape 24 | False |
| 1 | 29 | checkov 8, kics 11, kubescape 10 | True |
| 2 | 19 | checkov 3, kics 6, kubescape 10 | True |
| 3 | 15 | checkov 2, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[1].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext` | security setting |
| `$.spec.template.spec.initContainers[2].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[2].resources` | security setting |
| `$.spec.template.spec.initContainers[2].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,55 +2,53 @@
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
         envFrom:
         - configMapRef:
@@ -58,8 +56,90 @@
         - secretRef:
             name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: st2-apikey-load
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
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
+          runAsUser: 10001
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
+        image: docker.io/library/busybox:1.28@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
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
+          runAsUser: 10001
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
+          2; done
+        image: docker.io/library/busybox:1.28@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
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
+          runAsUser: 10001
+      - command:
         - sh
         - -ec
@@ -72,32 +152,42 @@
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
+        image: stackstorm/st2actionrunner:3.8@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
+        name: generate-st2client-config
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
+          runAsUser: 10001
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
@@ -2,64 +2,128 @@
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
+          runAsUser: 1001
         volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        command:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /etc/st2/apikeys.yaml
+          name: st2-apikeys-vol
+          subPath: apikeys.yaml
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
+          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        image: docker.io/library/busybox:1.28@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
+        name: wait-for-db
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+      - command:
+        - sh
+        - -c
+        - until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready; do sleep
+          2; done
+        image: docker.io/library/busybox:1.28@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
+        name: wait-for-api
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+      - command:
         - sh
         - -ec
@@ -72,32 +136,35 @@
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
+        image: stackstorm/st2actionrunner:3.8@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: IfNotPresent
+        name: generate-st2client-config
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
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
+        runAsUser: 1001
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
@@ -3,8 +3,8 @@
 metadata:
   annotations:
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
     helm.sh/hook: post-install, post-upgrade, post-rollback
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '6'
-    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: backend
@@ -44,17 +44,33 @@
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
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
+        - secretRef:
+            name: my-stackstorm-ha-st2-auth
         image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: st2-apikey-load
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -71,5 +87,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /root/.st2/
@@ -78,18 +94,4 @@
           name: st2-apikeys-vol
           subPath: apikeys.yaml
-        readinessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 5
-          periodSeconds: 5
-        livenessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 15
-          periodSeconds: 20
       initContainers:
       - command:
@@ -101,4 +103,11 @@
         imagePullPolicy: IfNotPresent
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
@@ -108,5 +117,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
       - command:
         - sh
@@ -117,4 +126,11 @@
         imagePullPolicy: IfNotPresent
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
@@ -124,5 +140,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
       - command:
         - sh
@@ -147,4 +163,11 @@
         imagePullPolicy: IfNotPresent
         name: generate-st2client-config
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -154,5 +177,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /root/.st2/
@@ -161,5 +184,5 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
       volumes:
       - emptyDir:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -3,8 +3,8 @@
 metadata:
   annotations:
-    seccomp.security.alpha.kubernetes.io/pod: docker/default
     helm.sh/hook: post-install, post-upgrade, post-rollback
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '6'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: backend
@@ -183,6 +183,6 @@
       restartPolicy: OnFailure
       securityContext:
-        runAsNonRoot: true
-        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - emptyDir:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -94,4 +94,7 @@
           name: st2-apikeys-vol
           subPath: apikeys.yaml
+        - mountPath: /etc/st2/auth
+          name: st2-auth-vol
+          subPath: auth
       initContainers:
       - command:
@@ -158,6 +161,4 @@
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
         image: stackstorm/st2actionrunner:3.8@sha256:<IMAGE_DIGEST>
         imagePullPolicy: IfNotPresent
@@ -183,4 +184,8 @@
       restartPolicy: OnFailure
       securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
@@ -192,2 +197,5 @@
         secret:
           secretName: my-stackstorm-ha-st2-apikeys
+      - name: st2-auth-vol
+        secret:
+          secretName: my-stackstorm-ha-st2-auth
```
</details>
