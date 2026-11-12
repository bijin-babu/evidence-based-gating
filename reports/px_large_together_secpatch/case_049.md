# case_049 · Deployment `my-edge-stack`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container emissary-ingress: securityContext
- container emissary-ingress: imagePullPolicy
- container wait-for-apiext: securityContext
- container wait-for-apiext: resources
- container wait-for-apiext: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.initContainers[0].args[0]`
- `$.spec.topologySpreadConstraints`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 6 |
| kubescape | 14 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -32,7 +32,8 @@
       annotations:
         checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
-        runAsUser: 8888
+        runAsUser: 10001
       serviceAccountName: my-edge-stack
       volumes:
@@ -46,7 +47,12 @@
       - name: wait-for-apiext
         image: istio/kubectl:1.5.10
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          runAsUser: 8888
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         command:
         - /bin/sh
@@ -73,8 +79,15 @@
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
@@ -95,4 +108,9 @@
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
