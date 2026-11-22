# case_049 · StatefulSet `my-hadoop-hadoop-hdfs-dn`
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
- container hdfs-dn: securityContext
- container hdfs-dn: livenessProbe
- container hdfs-dn: readinessProbe
- container hdfs-dn: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 5 |
| kubescape | 16 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -40,5 +40,5 @@
       - name: hdfs-dn
         image: farberg/apache-hadoop:3.3.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/bash
@@ -57,4 +57,28 @@
         - name: dfs
           mountPath: /root/hdfs/datanode
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        livenessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - ls /tmp/hadoop-config
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - ls /tmp/hadoop-config
+          initialDelaySeconds: 30
+          periodSeconds: 10
       volumes:
       - name: hadoop-config
@@ -63,2 +87,8 @@
       - name: dfs
         emptyDir: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
