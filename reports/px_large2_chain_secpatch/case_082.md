# case_082 · DaemonSet `my-alloy`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container alloy: securityContext
- container alloy: resources
- container alloy: livenessProbe
- container alloy: imagePullPolicy
- container config-reloader: securityContext
- container config-reloader: resources
- container config-reloader: livenessProbe
- container config-reloader: readinessProbe

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.metadata.annotations.container.security.kubernetes.io/alloy`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[1].image`
- `$.spec.updateStrategy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 21 | 4 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,5 +28,5 @@
       - name: alloy
         image: docker.io/grafana/alloy:v1.3.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - run
@@ -56,4 +56,30 @@
         - name: config
           mountPath: /etc/alloy
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          limits:
+            cpu: 200m
+            memory: 200Mi
+          requests:
+            cpu: 100m
+            memory: 100Mi
+        livenessProbe:
+          httpGet:
+            path: /-/healthy
+            port: 12345
+            scheme: HTTP
+          initialDelaySeconds: 10
+          timeoutSeconds: 1
       - name: config-reloader
         image: ghcr.io/jimmidyson/configmap-reload:v0.12.0
@@ -65,7 +91,32 @@
           mountPath: /etc/alloy
         resources:
+          limits:
+            cpu: 1m
+            memory: 5Mi
           requests:
             cpu: 1m
             memory: 5Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
       dnsPolicy: ClusterFirst
       volumes:
@@ -73,2 +124,9 @@
         configMap:
           name: my-alloy
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
```
