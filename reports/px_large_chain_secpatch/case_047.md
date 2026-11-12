# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container st2-apikey-load: securityContext
- container st2-apikey-load: resources
- container st2-apikey-load: livenessProbe
- container st2-apikey-load: readinessProbe
- container st2-apikey-load: imagePullPolicy
- container wait-for-db: securityContext
- container wait-for-db: resources
- container wait-for-api: securityContext
- container wait-for-api: resources
- container generate-st2client-config: securityContext
- container generate-st2client-config: resources

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env`
- `$.spec.template.spec.containers[0].envFrom.length`
- `$.spec.template.spec.imagePullSecrets`
- `$.spec.template.spec.initContainers[0].command[2]`
- `$.spec.template.spec.initContainers[0].image`
- `$.spec.template.spec.initContainers[1].command[2]`
- `$.spec.template.spec.initContainers[1].image`
- `$.spec.template.spec.initContainers[2].command[2]`
- `$.spec.template.spec.initContainers[2].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 2 |
| kics | 20 | 5 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext` | security setting |
| `$.spec.template.spec.initContainers[2].resources` | security setting |
| `$.spec.template.spec.initContainers[2].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -42,4 +42,19 @@
           \ ok;\n  do\n    echo 'Waiting for MongoDB Connection...'\n    sleep 2;\n\
           done\n"
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       - name: wait-for-api
         image: docker.io/library/busybox:1.28
@@ -50,4 +65,19 @@
         - "until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready;\n \
           \ do sleep 2;\ndone\n"
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       - name: generate-st2client-config
         image: stackstorm/st2actionrunner:3.8
@@ -76,8 +106,23 @@
 
           '
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       containers:
       - name: st2-apikey-load
         image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - st2
@@ -94,4 +139,33 @@
           mountPath: /etc/st2/apikeys.yaml
           subPath: apikeys.yaml
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
       volumes:
       - name: st2client-config-vol
@@ -102,2 +176,6 @@
           secretName: my-stackstorm-ha-st2-apikeys
       restartPolicy: OnFailure
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
