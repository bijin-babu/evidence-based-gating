# case_110 · Deployment `my-dagster-daemon`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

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
- container check-db-ready: livenessProbe
- container check-db-ready: readinessProbe
- container check-db-ready: imagePullPolicy
- container init-user-deployment-k8s-example-user-code-1: securityContext
- container init-user-deployment-k8s-example-user-code-1: resources
- container init-user-deployment-k8s-example-user-code-1: livenessProbe
- container init-user-deployment-k8s-example-user-code-1: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers.length`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.imagePullSecrets`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 21 | 5 |
| kubescape | 26 | 11 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].livenessProbe` | security setting |
| `$.spec.template.spec.initContainers[0].readinessProbe` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[1].livenessProbe` | security setting |
| `$.spec.template.spec.initContainers[1].readinessProbe` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -32,13 +32,16 @@
         checksum/dagster-workspace: f72c2cb7b19f03256212402e29d5d23231e4b01173aa2d756d5dfe09180902b4
         checksum/dagster-instance: b9e5dda9b1bce9d0a9620d1536044898d35e3cf01d57ab0ce49c0857e2ef39e1
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       imagePullSecrets: []
       serviceAccountName: my-dagster
       automountServiceAccountToken: true
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       initContainers:
       - name: check-db-ready
         image: library/postgres:14.6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -46,6 +49,27 @@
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
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        livenessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          tcpSocket:
+            port: 5432
+        readinessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          tcpSocket:
+            port: 5432
       - name: init-user-deployment-k8s-example-user-code-1
         image: docker.io/busybox:1.28
@@ -55,8 +79,41 @@
         - until nslookup k8s-example-user-code-1; do echo waiting for user service;
           sleep 2; done
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 10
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
+          runAsUser: 10000
         imagePullPolicy: Always
         image: docker.io/dagster/dagster-celery-k8s:1.8.7
@@ -82,5 +139,23 @@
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
