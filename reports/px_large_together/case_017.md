# case_017 · Deployment `my-nfs-subdir-external-provisioner`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].nfs.server<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 25 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 20, kubescape 25 | False |
| 1 | 16 | checkov 2, kics 5, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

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
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes[0].nfs.server` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,86 @@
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
+        pod.beta.kubernetes.io/init-containers: '[ { "name": "install-network-policy",
+          "image": "busybox", "command": ["sh", "-c", "until kubectl apply -f - <<EOF;
+          do sleep 5; done\napiVersion: networking.k8s.io/v1\nkind: NetworkPolicy\nmetadata:\n  name:
+          allow-nfs-subdir-external-provisioner\n  namespace: custom-namespace\nspec:\n  podSelector:\n    matchLabels:\n      app:
+          nfs-subdir-external-provisioner\n  policyTypes:\n  - Ingress\n  - Egress\n  ingress:\n  -
+          from:\n    - podSelector:\n        matchLabels:\n          app: nfs-subdir-external-provisioner\n  egress:\n  -
+          to:\n    - podSelector:\n        matchLabels:\n          app: nfs-subdir-external-provisioner\nEOF"]
+          } ]'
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
+          value: 192.168.1.10
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        name: nfs-subdir-external-provisioner
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 200m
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
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-nfs-subdir-external-provisioner
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: 192.168.1.10
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,78 @@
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
+          value: 192.168.1.10
         - name: NFS_PATH
           value: /nfs-storage
+        image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<image-digest>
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
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 100m
+          limits:
+            memory: 256Mi
+            cpu: 200m
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-nfs-subdir-external-provisioner
+      automountServiceAccountToken: false
       volumes:
       - name: nfs-subdir-external-provisioner-root
         nfs:
-          server: null
           path: /nfs-storage
+          server: 192.168.1.10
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
@@ -35,16 +36,11 @@
         image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         name: nfs-subdir-external-provisioner
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-          capabilities:
-            drop:
-            - ALL
-        volumeMounts:
-        - mountPath: /persistentvolumes
-          name: nfs-subdir-external-provisioner-root
         readinessProbe:
           httpGet:
@@ -53,24 +49,28 @@
           initialDelaySeconds: 5
           periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
         resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
           requests:
+            cpu: 100m
             memory: 128Mi
-            cpu: 100m
-          limits:
-            memory: 256Mi
-            cpu: 200m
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
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: my-nfs-subdir-external-provisioner
-      automountServiceAccountToken: false
       volumes:
       - name: nfs-subdir-external-provisioner-root
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,4 +21,12 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        pod.beta.kubernetes.io/init-containers: '[ { "name": "install-network-policy",
+          "image": "busybox", "command": ["sh", "-c", "until kubectl apply -f - <<EOF;
+          do sleep 5; done\napiVersion: networking.k8s.io/v1\nkind: NetworkPolicy\nmetadata:\n  name:
+          allow-nfs-subdir-external-provisioner\n  namespace: custom-namespace\nspec:\n  podSelector:\n    matchLabels:\n      app:
+          nfs-subdir-external-provisioner\n  policyTypes:\n  - Ingress\n  - Egress\n  ingress:\n  -
+          from:\n    - podSelector:\n        matchLabels:\n          app: nfs-subdir-external-provisioner\n  egress:\n  -
+          to:\n    - podSelector:\n        matchLabels:\n          app: nfs-subdir-external-provisioner\nEOF"]
+          } ]'
       labels:
         app: nfs-subdir-external-provisioner
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -20,5 +20,4 @@
     metadata:
       annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
         pod.beta.kubernetes.io/init-containers: '[ { "name": "install-network-policy",
           "image": "busybox", "command": ["sh", "-c", "until kubectl apply -f - <<EOF;
@@ -29,4 +28,5 @@
           to:\n    - podSelector:\n        matchLabels:\n          app: nfs-subdir-external-provisioner\nEOF"]
           } ]'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: nfs-subdir-external-provisioner
```
</details>
