# case_101 · Deployment `my-lgtm-distributed-tempo-querier`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container querier: securityContext
- container querier: resources
- container querier: livenessProbe
- container querier: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -37,8 +37,10 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-lgtm-distributed-tempo
       securityContext:
-        fsGroup: 1000
+        fsGroup: 10000
+        runAsUser: 10000
       enableServiceLinks: false
       containers:
@@ -48,5 +50,5 @@
         - -mem-ballast-size-mbs=1024
         image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: querier
         ports:
@@ -56,5 +58,11 @@
         - containerPort: 3100
           name: http-metrics
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,7 +71,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1000
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         readinessProbe:
           httpGet:
@@ -79,4 +87,10 @@
         - mountPath: /var/tempo
           name: tempo-querier-store
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
@@ -122,2 +136,3 @@
       - name: tempo-querier-store
         emptyDir: {}
+      automountServiceAccountToken: false
```
