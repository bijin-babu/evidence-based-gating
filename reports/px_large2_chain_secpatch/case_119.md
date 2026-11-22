# case_119 · Deployment `my-airflow-statsd`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container statsd: securityContext
- container statsd: resources
- container statsd: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.restartPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 13 | 4 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -29,10 +29,14 @@
       serviceAccountName: my-airflow-statsd
       securityContext:
-        runAsUser: 65534
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       restartPolicy: Always
       containers:
       - name: statsd
         image: quay.io/prometheus/statsd-exporter:v0.26.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -40,7 +44,16 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         args:
         - --statsd.mapping-config=/etc/statsd-exporter/mappings.yml
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         ports:
         - name: statsd-ingest
@@ -71,2 +84,3 @@
         configMap:
           name: my-airflow-statsd
+      automountServiceAccountToken: false
```
