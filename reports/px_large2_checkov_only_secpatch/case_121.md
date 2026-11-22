# case_121 · DaemonSet `my-ceph-csi-rbd-nodeplugin`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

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
- container csi-rbdplugin: securityContext
- container csi-rbdplugin: resources
- container csi-rbdplugin: livenessProbe
- container csi-rbdplugin: readinessProbe
- container csi-rbdplugin: imagePullPolicy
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

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.dnsPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 21 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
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
| `$.spec.template.spec.containers[2].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[2].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[2].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[2].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,8 +27,11 @@
         heritage: Helm
     spec:
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-ceph-csi-rbd-nodeplugin
-      hostNetwork: true
-      hostPID: true
+      hostNetwork: false
+      hostPID: false
       priorityClassName: system-node-critical
       dnsPolicy: ClusterFirstWithHostNet
@@ -36,5 +39,5 @@
       - name: csi-rbdplugin
         image: quay.io/cephcsi/cephcsi:v3.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --nodeid=$(NODE_ID)
@@ -65,9 +68,11 @@
           value: unix:///csi/csi-addons.sock
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_ADMIN
-          allowPrivilegeEscalation: true
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - name: socket-dir
@@ -104,11 +109,29 @@
           mountPath: /run/secrets/tokens
           readOnly: true
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        livenessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
+        readinessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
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
@@ -125,11 +148,29 @@
         - name: registration-dir
           mountPath: /registration
-        resources: {}
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+        livenessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
+        readinessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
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
@@ -153,5 +194,18 @@
         - name: socket-dir
           mountPath: /csi
-        resources: {}
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+        livenessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
+        readinessProbe:
+          initialDelaySeconds: 30
+          periodSeconds: 60
+          tcpSocket:
+            port: 8080
       volumes:
       - name: socket-dir
```
