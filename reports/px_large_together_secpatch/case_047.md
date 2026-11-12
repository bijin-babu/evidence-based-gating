# case_047 · Job `my-stackstorm-ha-job-st2-apikey-load`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container st2-apikey-load: securityContext
- container st2-apikey-load: resources
- container st2-apikey-load: imagePullPolicy
- container wait-for-db: securityContext
- container wait-for-db: resources
- container wait-for-db: imagePullPolicy
- container wait-for-api: securityContext
- container wait-for-api: resources
- container wait-for-api: imagePullPolicy
- container generate-st2client-config: securityContext
- container generate-st2client-config: resources
- container generate-st2client-config: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.imagePullSecrets`
- `$.spec.template.spec.initContainers[0].command[2]`
- `$.spec.template.spec.initContainers[1].command[2]`
- `$.spec.template.spec.initContainers[2].command[2]`
- `$.spec.template.spec.initContainers[2].env`
- `$.spec.template.spec.initContainers[2].envFrom`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 3 |
| kics | 20 | 6 |
| kubescape | 24 | 12 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext` | security setting |
| `$.spec.template.spec.initContainers[2].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[2].resources` | security setting |
| `$.spec.template.spec.initContainers[2].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -35,5 +35,5 @@
       - name: wait-for-db
         image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -42,7 +42,22 @@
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
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       - name: wait-for-api
         image: docker.io/library/busybox:1.28
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -50,7 +65,22 @@
         - "until nc -z -w 2 my-stackstorm-ha-st2api 9101 && echo st2api ready;\n \
           \ do sleep 2;\ndone\n"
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
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       - name: generate-st2client-config
         image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         envFrom:
         - configMapRef:
@@ -76,8 +106,23 @@
 
           '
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
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       containers:
       - name: st2-apikey-load
         image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - st2
@@ -94,4 +139,19 @@
           mountPath: /etc/st2/apikeys.yaml
           subPath: apikeys.yaml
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
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
       volumes:
       - name: st2client-config-vol
@@ -102,2 +162,6 @@
           secretName: my-stackstorm-ha-st2-apikeys
       restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      automountServiceAccountToken: false
```
