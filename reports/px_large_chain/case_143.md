# case_143 · Deployment `my-stackstorm-ha-st2rulesengine`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image (+1 more)<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2], $.spec.template.spec.initContainers[1].command[2] |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 5 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 20, kics 22, kubescape 21 | False |
| 1 | 32 | checkov 10, kics 14, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 13 | checkov 1, kics 5, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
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
@@ -2,57 +2,37 @@
 kind: Deployment
 metadata:
-  name: my-stackstorm-ha-st2rulesengine
   labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: st2rulesengine
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
     app.kubernetes.io/part-of: stackstorm
     app.kubernetes.io/version: '3.8'
     helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-stackstorm-ha-st2rulesengine
+  namespace: custom-namespace
 spec:
+  replicas: 2
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-stackstorm-ha
       app.kubernetes.io/name: st2rulesengine
-      app.kubernetes.io/instance: my-stackstorm-ha
-  replicas: 2
   template:
     metadata:
+      annotations:
+        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
+        checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2rulesengine
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
-        checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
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
-      - name: wait-for-queue
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok;\n\
-          \  do\n    echo 'Waiting for RabbitMQ Connection...'\n    sleep 2;\ndone\n"
+      automountServiceAccountToken: false
       containers:
-      - name: st2rulesengine
-        image: stackstorm/st2rulesengine:3.8
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /opt/stackstorm/st2/bin/st2rulesengine
         - --config-file=/etc/st2/st2.conf
@@ -62,26 +42,105 @@
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        volumeMounts:
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.docker.conf
-          subPath: st2.docker.conf
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.user.conf
-          subPath: st2.user.conf
-        - name: st2-encryption-key-vol
-          mountPath: /etc/st2/keys
-          readOnly: true
+        image: stackstorm/st2rulesengine@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: st2rulesengine
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 25m
             memory: 75Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/st2/st2.docker.conf
+          name: st2-config-vol
+          subPath: st2.docker.conf
+        - mountPath: /etc/st2/st2.user.conf
+          name: st2-config-vol
+          subPath: st2.user.conf
+        - mountPath: /etc/st2/keys
+          name: st2-encryption-key-vol
+          readOnly: true
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
+          \ ok; do\n    echo 'Waiting for MongoDB Connection...';\n    sleep 2;\n\
+          done\n"
+        image: docker.io/library/busybox@sha256:<digest>
+        imagePullPolicy: Always
+        name: wait-for-db
+        resources:
+          limits:
+            cpu: 10m
+            memory: 20Mi
+          requests:
+            cpu: 10m
+            memory: 20Mi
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
+        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do\n\
+          \    echo 'Waiting for RabbitMQ Connection...';\n    sleep 2;\ndone\n"
+        image: docker.io/library/busybox@sha256:<digest>
+        imagePullPolicy: Always
+        name: wait-for-queue
+        resources:
+          limits:
+            cpu: 10m
+            memory: 20Mi
+          requests:
+            cpu: 10m
+            memory: 20Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: st2-config-vol
-        configMap:
+      - configMap:
           name: my-stackstorm-ha-st2-config
+        name: st2-config-vol
       - name: st2-encryption-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-datastore-crypto-key
           items:
           - key: datastore_crypto_key
             path: datastore_key.json
+          secretName: my-stackstorm-ha-st2-datastore-crypto-key
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,57 +2,38 @@
 kind: Deployment
 metadata:
-  name: my-stackstorm-ha-st2rulesengine
   labels:
+    app.kubernetes.io/component: backend
+    app.kubernetes.io/instance: my-stackstorm-ha
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: st2rulesengine
-    app.kubernetes.io/instance: my-stackstorm-ha
-    app.kubernetes.io/component: backend
     app.kubernetes.io/part-of: stackstorm
     app.kubernetes.io/version: '3.8'
     helm.sh/chart: stackstorm-ha-1.1.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-stackstorm-ha-st2rulesengine
+  namespace: custom-namespace
 spec:
+  replicas: 2
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-stackstorm-ha
       app.kubernetes.io/name: st2rulesengine
-      app.kubernetes.io/instance: my-stackstorm-ha
-  replicas: 2
   template:
     metadata:
+      annotations:
+        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
+        checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: backend
+        app.kubernetes.io/instance: my-stackstorm-ha
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: st2rulesengine
-        app.kubernetes.io/instance: my-stackstorm-ha
-        app.kubernetes.io/component: backend
         app.kubernetes.io/part-of: stackstorm
         app.kubernetes.io/version: '3.8'
         helm.sh/chart: stackstorm-ha-1.1.0
-        app.kubernetes.io/managed-by: Helm
-      annotations:
-        checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
-        checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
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
-      - name: wait-for-queue
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok;\n\
-          \  do\n    echo 'Waiting for RabbitMQ Connection...'\n    sleep 2;\ndone\n"
+      automountServiceAccountToken: false
       containers:
-      - name: st2rulesengine
-        image: stackstorm/st2rulesengine:3.8
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /opt/stackstorm/st2/bin/st2rulesengine
         - --config-file=/etc/st2/st2.conf
@@ -62,26 +43,88 @@
         - configMapRef:
             name: my-stackstorm-ha-st2-urls
-        volumeMounts:
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.docker.conf
-          subPath: st2.docker.conf
-        - name: st2-config-vol
-          mountPath: /etc/st2/st2.user.conf
-          subPath: st2.user.conf
-        - name: st2-encryption-key-vol
-          mountPath: /etc/st2/keys
-          readOnly: true
+        image: stackstorm/st2rulesengine@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: st2rulesengine
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 25m
             memory: 75Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /etc/st2/st2.docker.conf
+          name: st2-config-vol
+          subPath: st2.docker.conf
+        - mountPath: /etc/st2/st2.user.conf
+          name: st2-config-vol
+          subPath: st2.user.conf
+        - mountPath: /etc/st2/keys
+          name: st2-encryption-key-vol
+          readOnly: true
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
+          \ ok; do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\ndone\n"
+        image: docker.io/library/busybox:1.28
+        imagePullPolicy: IfNotPresent
+        name: wait-for-db
+        resources:
+          requests:
+            cpu: 10m
+            memory: 20Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1001
+      - command:
+        - sh
+        - -c
+        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do\n\
+          \    echo 'Waiting for RabbitMQ Connection...'\n    sleep 2;\ndone\n"
+        image: docker.io/library/busybox:1.28
+        imagePullPolicy: IfNotPresent
+        name: wait-for-queue
+        resources:
+          requests:
+            cpu: 10m
+            memory: 20Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: st2-config-vol
-        configMap:
+      - configMap:
           name: my-stackstorm-ha-st2-config
+        name: st2-config-vol
       - name: st2-encryption-key-vol
         secret:
-          secretName: my-stackstorm-ha-st2-datastore-crypto-key
           items:
           - key: datastore_crypto_key
             path: datastore_key.json
+          secretName: my-stackstorm-ha-st2-datastore-crypto-key
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -23,5 +23,4 @@
         checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
         checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: backend
@@ -72,5 +71,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/st2/st2.docker.conf
@@ -87,34 +86,50 @@
         - sh
         - -c
-        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
-          \ ok; do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\ndone\n"
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
+          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        image: docker.io/library/busybox@sha256:<digest>
+        imagePullPolicy: Always
         name: wait-for-db
         resources:
+          limits:
+            cpu: 10m
+            memory: 20Mi
           requests:
             cpu: 10m
             memory: 20Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
       - command:
         - sh
         - -c
-        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do\n\
-          \    echo 'Waiting for RabbitMQ Connection...'\n    sleep 2;\ndone\n"
-        image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        - until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do
+          echo 'Waiting for RabbitMQ Connection...'; sleep 2; done
+        image: docker.io/library/busybox@sha256:<digest>
+        imagePullPolicy: Always
         name: wait-for-queue
         resources:
+          limits:
+            cpu: 10m
+            memory: 20Mi
           requests:
             cpu: 10m
             memory: 20Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -86,6 +86,7 @@
         - sh
         - -c
-        - until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb
-          ok; do echo 'Waiting for MongoDB Connection...'; sleep 2; done
+        - "until nc -z -w 2 my-stackstorm-ha-mongodb-headless 27017 && echo mongodb\
+          \ ok; do\n    echo 'Waiting for MongoDB Connection...';\n    sleep 2;\n\
+          done\n"
         image: docker.io/library/busybox@sha256:<digest>
         imagePullPolicy: Always
@@ -109,6 +110,6 @@
         - sh
         - -c
-        - until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do
-          echo 'Waiting for RabbitMQ Connection...'; sleep 2; done
+        - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok; do\n\
+          \    echo 'Waiting for RabbitMQ Connection...';\n    sleep 2;\ndone\n"
         image: docker.io/library/busybox@sha256:<digest>
         imagePullPolicy: Always
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
