# case_147 · Job `my-solr-operator-zookeeper-operator-pre-delete`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container pre-delete-job: securityContext
- container pre-delete-job: resources
- annotation seccomp.security.alpha.kubernetes.io/container

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -13,4 +13,6 @@
     metadata:
       name: my-solr-operator-zookeeper-operator-pre-delete
+      annotations:
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
     spec:
       serviceAccountName: my-solr-operator-zookeeper-operator-pre-delete
@@ -25,4 +27,19 @@
           mountPath: /scripts
           readOnly: true
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 100m
+          limits:
+            memory: 256Mi
+            cpu: 200m
       volumes:
       - name: sh
@@ -30,2 +47,7 @@
           name: my-solr-operator-zookeeper-operator-pre-delete
           defaultMode: 365
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
