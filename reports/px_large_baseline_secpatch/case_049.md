# case_049 · Deployment `my-edge-stack`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container emissary-ingress: securityContext
- container emissary-ingress: imagePullPolicy
- container wait-for-apiext: securityContext
- container wait-for-apiext: resources
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.initContainers[0].args[0]`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -32,4 +32,5 @@
       annotations:
         checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
@@ -48,4 +49,7 @@
         imagePullPolicy: IfNotPresent
         securityContext:
+          capabilities:
+            drop:
+            - ALL
           runAsUser: 8888
         command:
@@ -73,8 +77,15 @@
           \ available within the timeout\"\n    fi\n  else\n    echo \"$deployment_name.$deployment_namespace\
           \ does not exist yet. Waiting...\"\n    sleep 3\n  fi\ndone\n"
+        resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
       containers:
       - name: emissary-ingress
         image: docker.io/datawire/aes:3.11.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -95,4 +106,9 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         livenessProbe:
           httpGet:
```
