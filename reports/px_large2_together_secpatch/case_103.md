# case_103 · Pod `my-nats-test-request-reply`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container nats-box: securityContext
- container nats-box: resources
- container nats-box: livenessProbe
- container nats-box: readinessProbe
- container nats-box: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -33,4 +33,38 @@
     - mountPath: /etc/nats-contexts
       name: contexts
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
+    livenessProbe:
+      exec:
+        command:
+        - sh
+        - -c
+        - nats reply --echo echo & pid="$!" && sleep 1 && nats request echo hi > /tmp/resp
+          && grep -qF hi /tmp/resp
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      exec:
+        command:
+        - sh
+        - -c
+        - nats reply --echo echo & pid="$!" && sleep 1 && nats request echo hi > /tmp/resp
+          && grep -qF hi /tmp/resp
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    imagePullPolicy: Always
   enableServiceLinks: false
   restartPolicy: Never
@@ -39,2 +73,8 @@
     secret:
       secretName: my-nats-box-contexts
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```
