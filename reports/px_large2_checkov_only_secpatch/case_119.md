# case_119 · Deployment `my-airflow-statsd`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container statsd: securityContext
- container statsd: resources
- container statsd: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.restartPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,4 +22,6 @@
         component: statsd
         release: my-airflow
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       nodeSelector: {}
@@ -34,5 +36,5 @@
       - name: statsd
         image: quay.io/prometheus/statsd-exporter:v0.26.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -40,7 +42,11 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - --statsd.mapping-config=/etc/statsd-exporter/mappings.yml
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
         ports:
         - name: statsd-ingest
@@ -71,2 +77,3 @@
         configMap:
           name: my-airflow-statsd
+      automountServiceAccountToken: false
```
