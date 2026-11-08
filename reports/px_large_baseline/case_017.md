# case_017 · Deployment `my-nfs-subdir-external-provisioner`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].nfs.server<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes[0].nfs.server` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,73 @@
 kind: Deployment
 metadata:
-  name: my-nfs-subdir-external-provisioner
   labels:
+    app: nfs-subdir-external-provisioner
     chart: nfs-subdir-external-provisioner-4.0.18
     heritage: Helm
-    app: nfs-subdir-external-provisioner
     release: my-nfs-subdir-external-provisioner
+  name: my-nfs-subdir-external-provisioner
+  namespace: custom-namespace
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
   selector:
     matchLabels:
       app: nfs-subdir-external-provisioner
       release: my-nfs-subdir-external-provisioner
+  strategy:
+    type: Recreate
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: nfs-subdir-external-provisioner
         release: my-nfs-subdir-external-provisioner
     spec:
-      serviceAccountName: my-nfs-subdir-external-provisioner
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: nfs-subdir-external-provisioner
-        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner:v4.0.2
-        imagePullPolicy: IfNotPresent
-        securityContext: {}
-        volumeMounts:
-        - name: nfs-subdir-external-provisioner-root
-          mountPath: /persistentvolumes
-        env:
+      - env:
         - name: PROVISIONER_NAME
           value: cluster.local/my-nfs-subdir-external-provisioner
         - name: NFS_SERVER
-          value: null
+          value: 192.168.1.100
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        name: nfs-subdir-external-provisioner
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /persistentvolumes
+          name: nfs-subdir-external-provisioner-root
+        livenessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        resources:
+          requests:
+            memory: 64Mi
+            cpu: 250m
+          limits:
+            memory: 128Mi
+            cpu: 500m
+      securityContext:
+        runAsUser: 1000
+      serviceAccountName: my-nfs-subdir-external-provisioner
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: 192.168.1.100
```
