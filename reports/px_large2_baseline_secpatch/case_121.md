# case_121 · DaemonSet `my-ceph-csi-rbd-nodeplugin`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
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
- container driver-registrar: imagePullPolicy
- container liveness-prometheus: securityContext
- container liveness-prometheus: resources
- container liveness-prometheus: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.dnsPolicy`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[2].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[2].resources.limits` | security setting |
| `$.spec.template.spec.containers[2].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[2].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[2].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,8 +27,12 @@
         heritage: Helm
     spec:
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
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
@@ -36,5 +40,5 @@
       - name: csi-rbdplugin
         image: quay.io/cephcsi/cephcsi:v3.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --nodeid=$(NODE_ID)
@@ -65,9 +69,13 @@
           value: unix:///csi/csi-addons.sock
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_ADMIN
-          allowPrivilegeEscalation: true
+            add: []
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - name: socket-dir
@@ -104,11 +112,29 @@
           mountPath: /run/secrets/tokens
           readOnly: true
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 10
       - name: driver-registrar
         securityContext:
-          privileged: true
-          allowPrivilegeEscalation: true
+          allowPrivilegeEscalation: false
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: registry.k8s.io/sig-storage/csi-node-driver-registrar:v2.11.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --v=5
@@ -125,11 +151,17 @@
         - name: registration-dir
           mountPath: /registration
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
       - name: liveness-prometheus
         securityContext:
-          privileged: true
-          allowPrivilegeEscalation: true
+          allowPrivilegeEscalation: false
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: quay.io/cephcsi/cephcsi:v3.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --type=liveness
@@ -153,5 +185,8 @@
         - name: socket-dir
           mountPath: /csi
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
       volumes:
       - name: socket-dir
```
