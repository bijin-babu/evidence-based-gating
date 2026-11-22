# case_121 · DaemonSet `my-ceph-csi-rbd-nodeplugin`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod hostNetwork = false
- pod hostPID = false
- container driver-registrar: securityContext
- container driver-registrar: resources
- container driver-registrar: livenessProbe
- container driver-registrar: readinessProbe
- container driver-registrar: imagePullPolicy
- container liveness-prometheus: securityContext
- container liveness-prometheus: resources
- container liveness-prometheus: livenessProbe
- container liveness-prometheus: readinessProbe
- container liveness-prometheus: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (25):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].imagePullPolicy`
- `$.spec.template.spec.containers[0].livenessProbe`
- `$.spec.template.spec.containers[0].name`
- `$.spec.template.spec.containers[0].readinessProbe`
- `$.spec.template.spec.containers[0].resources.limits`
- `$.spec.template.spec.containers[0].resources.requests`
- `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation`
- `$.spec.template.spec.containers[0].securityContext.capabilities.add`
- `$.spec.template.spec.containers[0].securityContext.capabilities.drop`
- `$.spec.template.spec.containers[0].securityContext.privileged`
- `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem`
- `$.spec.template.spec.containers[0].securityContext.runAsNonRoot`
- `$.spec.template.spec.containers[0].securityContext.runAsUser`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[2].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[3].readOnly`
- `$.spec.template.spec.dnsPolicy`
- `$.spec.template.spec.volumes[5].hostPath.type`
- `$.spec.template.spec.volumes[6].hostPath.type`
- `$.spec.template.spec.volumes[7].hostPath.type`
- `$.spec.template.spec.volumes[8].hostPath.type`
- `$.spec.template.spec.volumes[9].hostPath.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 21 | 1 |
| kics | 28 | 7 |
| kubescape | 31 | 12 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[1].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[2].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[2].livenessProbe` | security setting |
| `$.spec.template.spec.containers[2].readinessProbe` | security setting |
| `$.spec.template.spec.containers[2].resources.limits` | security setting |
| `$.spec.template.spec.containers[2].resources.requests` | security setting |
| `$.spec.template.spec.containers[2].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[2].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[2].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[2].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,9 +26,13 @@
         release: my-ceph-csi-rbd
         heritage: Helm
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-ceph-csi-rbd-nodeplugin
-      hostNetwork: true
-      hostPID: true
+      hostNetwork: false
+      hostPID: false
       priorityClassName: system-node-critical
       dnsPolicy: ClusterFirstWithHostNet
@@ -107,8 +111,13 @@
       - name: driver-registrar
         securityContext:
-          privileged: true
-          allowPrivilegeEscalation: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: registry.k8s.io/sig-storage/csi-node-driver-registrar:v2.11.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --v=5
@@ -125,11 +134,34 @@
         - name: registration-dir
           mountPath: /registration
-        resources: {}
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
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
       - name: liveness-prometheus
         securityContext:
-          privileged: true
-          allowPrivilegeEscalation: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: quay.io/cephcsi/cephcsi:v3.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --type=liveness
@@ -153,5 +185,23 @@
         - name: socket-dir
           mountPath: /csi
-        resources: {}
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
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
       volumes:
       - name: socket-dir
```
