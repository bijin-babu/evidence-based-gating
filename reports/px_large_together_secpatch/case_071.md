# case_071 · DaemonSet `my-fluent-bit`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container fluent-bit: securityContext
- container fluent-bit: resources
- container fluent-bit: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 22 | 7 |
| kubescape | 23 | 11 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,4 +22,5 @@
       annotations:
         checksum/config: f849ae7c07b04553519b700b7e29762089b4eb3b0f535219272c954d4aceaf65
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-fluent-bit
@@ -29,5 +30,5 @@
       - name: fluent-bit
         image: cr.fluentbit.io/fluent/fluent-bit:3.1.7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /fluent-bit/bin/fluent-bit
@@ -58,4 +59,19 @@
           name: etcmachineid
           readOnly: true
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
+            cpu: 100m
+            memory: 256Mi
       volumes:
       - name: config
@@ -72,2 +88,5 @@
           type: File
         name: etcmachineid
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
```
