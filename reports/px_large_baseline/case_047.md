# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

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
| `$.spec.template.spec.initContainers[2].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,39 +2,71 @@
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
+      containers:
+      - command:
+        - st2
+        - apikey
+        - load
+        - /etc/st2/apikeys.yaml
+        envFrom:
+        - configMapRef:
+            name: my-stackstorm-ha-st2-urls
+        image: stackstorm/st2actionrunner@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: st2-apikey-load
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /etc/st2/apikeys.yaml
+          name: st2-apikeys-vol
+          subPath: apikeys.yaml
       imagePullSecrets: null
       initContainers:
-      - name: wait-for-db
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - sh
         - -c
@@ -42,24 +74,16 @@
           \ ok;\n  do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\n\
           done\n"
-      - name: wait-for-api
         image: docker.io/library/busybox:1.28
         imagePullPolicy: IfNotPresent
-        command:
+        name: wait-for-db
+      - command:
         - sh
         - -c
         - "until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready;\n \
           \ do sleep 2;\ndone\n"
-      - name: generate-st2client-config
-        image: stackstorm/st2actionrunner:3.8
+        image: docker.io/library/busybox:1.28
         imagePullPolicy: IfNotPresent
-        envFrom:
-        - configMapRef:
-            name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
-        volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        command:
+        name: wait-for-api
+      - command:
         - sh
         - -ec
@@ -76,28 +100,35 @@
 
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
+        image: stackstorm/st2actionrunner:3.8
+        imagePullPolicy: IfNotPresent
+        name: generate-st2client-config
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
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
+        runAsUser: 1000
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
+      automountServiceAccountToken: false
```
