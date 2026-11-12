# case_100 · Deployment `my-stackstorm-ha-st2client`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container st2client: securityContext
- container st2client: resources
- container st2client: livenessProbe
- container st2client: readinessProbe
- container st2client: imagePullPolicy
- container generate-st2client-config: securityContext
- container generate-st2client-config: resources
- container generate-st2client-config: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.imagePullSecrets`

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
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,4 +34,5 @@
         checksum/ssh: 4b68ae60d45683aaf1deadcfc231824458cb6d84eb4a66c84dccc27f181ef070
         checksum/datastore-key: 64bcf7bb1c494765f699982fb82187f5926ade2d228036efc992e4784edd8583
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       imagePullSecrets: null
@@ -39,5 +40,5 @@
       - name: generate-st2client-config
         image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         envFrom:
         - configMapRef:
@@ -63,8 +64,20 @@
 
           '
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          runAsNonRoot: true
+          runAsUser: 1000
+          readOnlyRootFilesystem: true
+        resources:
+          requests:
+            cpu: 5m
+            memory: 5Mi
       containers:
       - name: st2client
         image: stackstorm/st2actionrunner:3.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: ST2CLIENT
@@ -107,4 +120,29 @@
             cpu: 5m
             memory: 5Mi
+          limits:
+            cpu: 100m
+            memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          runAsNonRoot: true
+          runAsUser: 1000
+          readOnlyRootFilesystem: true
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
       volumes:
       - name: st2-encryption-key-vol
@@ -133,2 +171,8 @@
         configMap:
           name: my-stackstorm-ha-st2client-post-start-script
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
