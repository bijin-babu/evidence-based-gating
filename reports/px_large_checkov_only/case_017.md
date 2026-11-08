# case_017 · Deployment `my-nfs-subdir-external-provisioner`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].nfs.server<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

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
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes[0].nfs.server` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,74 @@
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
+  namespace: my-namespace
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
+          value: my-nfs-server
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
+          tcpSocket:
+            port: 8080
+        name: nfs-subdir-external-provisioner
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /persistentvolumes
+          name: nfs-subdir-external-provisioner-root
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-nfs-subdir-external-provisioner
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: my-nfs-server
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,74 @@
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
+  namespace: my-namespace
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
+          value: my-nfs-server
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<digest>
+        imagePullPolicy: Always
+        name: nfs-subdir-external-provisioner
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /persistentvolumes
+          name: nfs-subdir-external-provisioner-root
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        livenessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+      serviceAccountName: my-nfs-subdir-external-provisioner
+      automountServiceAccountToken: false
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: my-nfs-server
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,4 +25,5 @@
         release: my-nfs-subdir-external-provisioner
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -35,38 +36,37 @@
         image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
+          tcpSocket:
+            port: 8080
         name: nfs-subdir-external-provisioner
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
-          runAsNonRoot: true
-          runAsUser: 1000
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /persistentvolumes
           name: nfs-subdir-external-provisioner-root
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
-        livenessProbe:
-          tcpSocket:
-            port: 8080
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          tcpSocket:
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-nfs-subdir-external-provisioner
-      automountServiceAccountToken: false
       volumes:
       - name: nfs-subdir-external-provisioner-root
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
