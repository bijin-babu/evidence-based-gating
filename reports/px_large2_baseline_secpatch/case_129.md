# case_129 · Deployment `my-sentry-ingest-occurrences`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container sentry-ingest-occurrences: securityContext
- container sentry-ingest-occurrences: resources
- container sentry-ingest-occurrences: readinessProbe
- container sentry-ingest-occurrences: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -37,5 +37,5 @@
       - name: sentry-ingest-occurrences
         image: getsentry/sentry:24.7.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sentry
@@ -86,5 +86,26 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1000
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 30
       volumes:
       - name: config
@@ -93,2 +114,8 @@
       - name: sentry-data
         emptyDir: {}
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        runAsGroup: 3000
+        fsGroup: 2000
+      automountServiceAccountToken: false
```
