# case_101 · Deployment `my-lgtm-distributed-tempo-querier`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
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

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 15 | 4 |
| kubescape | 20 | 7 |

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
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -37,8 +37,14 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-lgtm-distributed-tempo
       securityContext:
-        fsGroup: 1000
+        fsGroup: 10000
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       enableServiceLinks: false
       containers:
@@ -48,5 +54,5 @@
         - -mem-ballast-size-mbs=1024
         image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: querier
         ports:
@@ -56,5 +62,11 @@
         - containerPort: 3100
           name: http-metrics
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,7 +75,11 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1000
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
         readinessProbe:
           httpGet:
@@ -79,4 +95,10 @@
         - mountPath: /var/tempo
           name: tempo-querier-store
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
@@ -122,2 +144,3 @@
       - name: tempo-querier-store
         emptyDir: {}
+      automountServiceAccountToken: false
```
