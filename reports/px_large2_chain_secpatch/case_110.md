# case_110 · Deployment `my-dagster-daemon`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container dagster: securityContext
- container dagster: resources
- container dagster: livenessProbe
- container dagster: readinessProbe
- container check-db-ready: securityContext
- container check-db-ready: resources
- container init-user-deployment-k8s-example-user-code-1: securityContext
- container init-user-deployment-k8s-example-user-code-1: resources

**Skipped – proposed by the LLM but NOT applied (16):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.metadata.annotations.container.security.kubernetes.io/dagster`
- `$.spec.template.spec.annotations`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[0].image`
- `$.spec.template.spec.initContainers[1].image`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 21 | 4 |
| kubescape | 26 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,5 +36,9 @@
       serviceAccountName: my-dagster
       automountServiceAccountToken: true
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       initContainers:
       - name: check-db-ready
@@ -46,6 +50,19 @@
         - until pg_isready -h my-dagster-postgresql -p 5432 -U test; do echo waiting
           for database; sleep 2; done;
-        securityContext: {}
-        resources: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       - name: init-user-deployment-k8s-example-user-code-1
         image: docker.io/busybox:1.28
@@ -55,8 +72,29 @@
         - until nslookup k8s-example-user-code-1; do echo waiting for user service;
           sleep 2; done
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       containers:
       - name: dagster
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         imagePullPolicy: Always
         image: docker.io/dagster/dagster-celery-k8s:1.8.7
@@ -82,5 +120,23 @@
         - name: dagster-workspace-yaml
           mountPath: /dagster-workspace/
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
       nodeSelector: {}
       volumes:
```
