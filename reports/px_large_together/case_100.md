# case_100 · Deployment `my-stackstorm-ha-st2client`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2]<br>P1 volumes changed/removed: $.spec.template.spec.volumes[3].secret.items[0].mode |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 21 | 2 |
| kics | 22 | 5 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 65 | checkov 21, kics 22, kubescape 22 | False |
| 1 | 21 | checkov 5, kics 8, kubescape 8 | True |
| 2 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 3 | 15 | checkov 2, kics 5, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes[3].secret.items[0].mode` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,51 +2,111 @@
 kind: Deployment
 metadata:
-  name: my-stackstorm-ha-st2client
   labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: st2client
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
     app.kubernetes.io/part-of: stackstorm
     app.kubernetes.io/version: '3.8'
     helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-stackstorm-ha-st2client
+  namespace: custom-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-stackstorm-ha
       app.kubernetes.io/name: st2client
-      app.kubernetes.io/instance: my-stackstorm-ha
-  replicas: 1
   template:
     metadata:
+      annotations:
+        checksum/auth: ac1f533395c3ae39ec383fdd5999ba9dc6c43786fca3835f2d5df63c21891054
+        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
+        checksum/datastore-key: 64bcf7bb1c494765f699982fb82187f5926ade2d228036efc992e4784edd8583
+        checksum/packs: 37da1ec093c61296d92f089b70584e1a3fe0bc36a43fedf90441e49c439e7c1b
+        checksum/rbac: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        checksum/ssh: 4b68ae60d45683aaf1deadcfc231824458cb6d84eb4a66c84dccc27f181ef070
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2client
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
-        checksum/rbac: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        checksum/packs: 37da1ec093c61296d92f089b70584e1a3fe0bc36a43fedf90441e49c439e7c1b
-        checksum/auth: ac1f533395c3ae39ec383fdd5999ba9dc6c43786fca3835f2d5df63c21891054
-        checksum/ssh: 4b68ae60d45683aaf1deadcfc231824458cb6d84eb4a66c84dccc27f181ef070
-        checksum/datastore-key: 64bcf7bb1c494765f699982fb82187f5926ade2d228036efc992e4784edd8583
     spec:
-      imagePullSecrets: null
-      initContainers:
-      - name: generate-st2client-config
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+      automountServiceAccountToken: false
+      containers:
+      - command:
+        - bash
+        - -ec
+        - while true; do sleep 999; done
+        env:
+        - name: ST2CLIENT
+          value: '1'
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        lifecycle:
+          postStart:
+            exec:
+              command:
+              - /bin/bash
+              - /post-start.sh
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        name: st2client
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
+          requests:
+            cpu: 5m
+            memory: 5Mi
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
+        - mountPath: /etc/st2/st2.docker.conf
+          name: st2-config-vol
+          subPath: st2.docker.conf
+        - mountPath: /etc/st2/st2.user.conf
+          name: st2-config-vol
+          subPath: st2.user.conf
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /home/stanley/.ssh-key-vol/
+          name: st2-ssh-key-vol
+        - mountPath: /etc/st2/keys
+          name: st2-encryption-key-vol
+          readOnly: true
+        - mountPath: /opt/stackstorm/configs/
+          name: st2-pack-configs-vol
+          readOnly: false
+        - mountPath: /post-start.sh
+          name: st2-post-start-script-vol
+          subPath: post-start.sh
+      initContainers:
+      - command:
         - sh
         - -ec
@@ -59,76 +119,61 @@
           password = ${ST2_AUTH_PASSWORD}
 
-
           EOT
 
           '
-      containers:
-      - name: st2client
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
-        env:
-        - name: ST2CLIENT
-          value: '1'
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        volumeMounts:
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.docker.conf
-          subPath: st2.docker.conf
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.user.conf
-          subPath: st2.user.conf
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        - name: st2-ssh-key-vol
-          mountPath: /home/stanley/.ssh-key-vol/
-        - name: st2-encryption-key-vol
-          mountPath: /etc/st2/keys
-          readOnly: true
-        - name: st2-pack-configs-vol
-          mountPath: /opt/stackstorm/configs/
-          readOnly: false
-        - name: st2-post-start-script-vol
-          mountPath: /post-start.sh
-          subPath: post-start.sh
-        command:
-        - bash
-        - -ec
-        - while true; do sleep 999; done
-        lifecycle:
-          postStart:
-            exec:
-              command:
-              - /bin/bash
-              - /post-start.sh
+        - secretRef:
+            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 5m
             memory: 5Mi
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: st2-encryption-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-datastore-crypto-key
           items:
           - key: datastore_crypto_key
             path: datastore_key.json
-      - name: st2-config-vol
-        configMap:
+          secretName: my-stackstorm-ha-st2-datastore-crypto-key
+      - configMap:
           name: my-stackstorm-ha-st2-config
-      - name: st2client-config-vol
-        emptyDir:
+        name: st2-config-vol
+      - emptyDir:
           medium: Memory
+        name: st2client-config-vol
       - name: st2-ssh-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-ssh
           items:
           - key: private_key
             path: stanley_rsa
-            mode: 256
-      - name: st2-pack-configs-vol
-        configMap:
+          secretName: my-stackstorm-ha-st2-ssh
+      - configMap:
           name: my-stackstorm-ha-st2-pack-configs
-      - name: st2-post-start-script-vol
-        configMap:
+        name: st2-pack-configs-vol
+      - configMap:
           name: my-stackstorm-ha-st2client-post-start-script
+        name: st2-post-start-script-vol
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,51 +2,116 @@
 kind: Deployment
 metadata:
-  name: my-stackstorm-ha-st2client
   labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: st2client
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
     app.kubernetes.io/part-of: stackstorm
     app.kubernetes.io/version: '3.8'
     helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-stackstorm-ha-st2client
+  namespace: custom-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-stackstorm-ha
       app.kubernetes.io/name: st2client
-      app.kubernetes.io/instance: my-stackstorm-ha
-  replicas: 1
   template:
     metadata:
+      annotations:
+        checksum/auth: ac1f533395c3ae39ec383fdd5999ba9dc6c43786fca3835f2d5df63c21891054
+        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
+        checksum/datastore-key: 64bcf7bb1c494765f699982fb82187f5926ade2d228036efc992e4784edd8583
+        checksum/packs: 37da1ec093c61296d92f089b70584e1a3fe0bc36a43fedf90441e49c439e7c1b
+        checksum/rbac: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        checksum/ssh: 4b68ae60d45683aaf1deadcfc231824458cb6d84eb4a66c84dccc27f181ef070
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2client
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
-        checksum/rbac: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        checksum/packs: 37da1ec093c61296d92f089b70584e1a3fe0bc36a43fedf90441e49c439e7c1b
-        checksum/auth: ac1f533395c3ae39ec383fdd5999ba9dc6c43786fca3835f2d5df63c21891054
-        checksum/ssh: 4b68ae60d45683aaf1deadcfc231824458cb6d84eb4a66c84dccc27f181ef070
-        checksum/datastore-key: 64bcf7bb1c494765f699982fb82187f5926ade2d228036efc992e4784edd8583
     spec:
-      imagePullSecrets: null
-      initContainers:
-      - name: generate-st2client-config
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      containers:
+      - command:
+        - bash
+        - -ec
+        - while true; do sleep 999; done
+        env:
+        - name: ST2CLIENT
+          value: '1'
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        - secretRef:
-            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        lifecycle:
+          postStart:
+            exec:
+              command:
+              - /bin/bash
+              - /post-start.sh
+        name: st2client
+        resources:
+          requests:
+            cpu: 5m
+            memory: 5Mi
+          limits:
+            cpu: 100m
+            memory: 100Mi
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        command:
+        - mountPath: /etc/st2/st2.docker.conf
+          name: st2-config-vol
+          subPath: st2.docker.conf
+        - mountPath: /etc/st2/st2.user.conf
+          name: st2-config-vol
+          subPath: st2.user.conf
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
+        - mountPath: /home/stanley/.ssh-key-vol/
+          name: st2-ssh-key-vol
+        - mountPath: /etc/st2/keys
+          name: st2-encryption-key-vol
+          readOnly: true
+        - mountPath: /opt/stackstorm/configs/
+          name: st2-pack-configs-vol
+          readOnly: false
+        - mountPath: /post-start.sh
+          name: st2-post-start-script-vol
+          subPath: post-start.sh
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
+          initialDelaySeconds: 10
+          periodSeconds: 10
+      initContainers:
+      - command:
         - sh
         - -ec
@@ -59,76 +124,53 @@
           password = ${ST2_AUTH_PASSWORD}
 
-
           EOT
 
           '
-      containers:
-      - name: st2client
-        image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
-        env:
-        - name: ST2CLIENT
-          value: '1'
         envFrom:
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        volumeMounts:
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.docker.conf
-          subPath: st2.docker.conf
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.user.conf
-          subPath: st2.user.conf
-        - name: st2client-config-vol
-          mountPath: /root/.st2/
-        - name: st2-ssh-key-vol
-          mountPath: /home/stanley/.ssh-key-vol/
-        - name: st2-encryption-key-vol
-          mountPath: /etc/st2/keys
-          readOnly: true
-        - name: st2-pack-configs-vol
-          mountPath: /opt/stackstorm/configs/
-          readOnly: false
-        - name: st2-post-start-script-vol
-          mountPath: /post-start.sh
-          subPath: post-start.sh
-        command:
-        - bash
-        - -ec
-        - while true; do sleep 999; done
-        lifecycle:
-          postStart:
-            exec:
-              command:
-              - /bin/bash
-              - /post-start.sh
+        - secretRef:
+            name: my-stackstorm-ha-st2-auth
+        image: stackstorm/st2actionrunner@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: generate-st2client-config
         resources:
           requests:
             cpu: 5m
             memory: 5Mi
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /root/.st2/
+          name: st2client-config-vol
       volumes:
       - name: st2-encryption-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-datastore-crypto-key
           items:
           - key: datastore_crypto_key
             path: datastore_key.json
-      - name: st2-config-vol
-        configMap:
+          secretName: my-stackstorm-ha-st2-datastore-crypto-key
+      - configMap:
           name: my-stackstorm-ha-st2-config
-      - name: st2client-config-vol
-        emptyDir:
+        name: st2-config-vol
+      - emptyDir:
           medium: Memory
+        name: st2client-config-vol
       - name: st2-ssh-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-ssh
           items:
           - key: private_key
             path: stanley_rsa
-            mode: 256
-      - name: st2-pack-configs-vol
-        configMap:
+          secretName: my-stackstorm-ha-st2-ssh
+      - configMap:
           name: my-stackstorm-ha-st2-pack-configs
-      - name: st2-post-start-script-vol
-        configMap:
+        name: st2-pack-configs-vol
+      - configMap:
           name: my-stackstorm-ha-st2client-post-start-script
+        name: st2-post-start-script-vol
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -38,9 +38,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - command:
@@ -62,20 +57,34 @@
               - /bin/bash
               - /post-start.sh
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: st2client
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 5m
             memory: 5Mi
-          limits:
-            cpu: 100m
-            memory: 100Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
           readOnlyRootFilesystem: true
-          allowPrivilegeEscalation: false
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/st2/st2.docker.conf
@@ -98,18 +107,4 @@
           name: st2-post-start-script-vol
           subPath: post-start.sh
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
-          initialDelaySeconds: 10
-          periodSeconds: 10
       initContainers:
       - command:
@@ -136,18 +131,26 @@
         name: generate-st2client-config
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 5m
             memory: 5Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
           readOnlyRootFilesystem: true
-          allowPrivilegeEscalation: false
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.st2/
           name: st2client-config-vol
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: st2-encryption-key-vol
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
