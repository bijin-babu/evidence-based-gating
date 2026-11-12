# case_143 · Deployment `my-stackstorm-ha-st2rulesengine`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container st2rulesengine: securityContext
- container st2rulesengine: resources
- container st2rulesengine: livenessProbe
- container st2rulesengine: readinessProbe
- container st2rulesengine: imagePullPolicy
- container wait-for-db: securityContext
- container wait-for-db: resources
- container wait-for-db: imagePullPolicy
- container wait-for-queue: securityContext
- container wait-for-queue: resources
- container wait-for-queue: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.imagePullSecrets`
- `$.spec.template.spec.initContainers[0].command[2]`
- `$.spec.template.spec.initContainers[1].command[2]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 6 |
| kubescape | 21 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,4 +30,5 @@
         checksum/config: 3cf0b3c55d12ae0bae09152a641613a976bc6a09c3df2a0bdc72162fe44d27f8
         checksum/datastore-key: 8b81427cd0a11fc96fcbf7c0b3fd342312f819e2a999ecf4eaa1574e86129a9e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       imagePullSecrets: null
@@ -35,5 +36,5 @@
       - name: wait-for-db
         image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -42,7 +43,22 @@
           \ ok;\n  do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\n\
           done\n"
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 50m
+            memory: 50Mi
+          requests:
+            cpu: 10m
+            memory: 20Mi
       - name: wait-for-queue
         image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -50,8 +66,23 @@
         - "until nc -z -w 2 my-stackstorm-ha-rabbitmq 5672 && echo rabbitmq ok;\n\
           \  do\n    echo 'Waiting for RabbitMQ Connection...'\n    sleep 2;\ndone\n"
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 50m
+            memory: 50Mi
+          requests:
+            cpu: 10m
+            memory: 20Mi
       containers:
       - name: st2rulesengine
         image: stackstorm/st2rulesengine:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /opt/stackstorm/st2/bin/st2rulesengine
@@ -73,7 +104,28 @@
           readOnly: true
         resources:
+          limits:
+            cpu: 100m
+            memory: 150Mi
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
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
+          tcpSocket:
+            port: 8080
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
       volumes:
       - name: st2-config-vol
@@ -86,2 +138,9 @@
           - key: datastore_crypto_key
             path: datastore_key.json
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+      automountServiceAccountToken: false
```
