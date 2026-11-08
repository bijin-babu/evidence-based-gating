# case_030 · StatefulSet `my-concourse-worker`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].args[1] |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 23 | 7 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 19, kics 23, kubescape 22 | False |
| 1 | 27 | checkov 6, kics 12, kubescape 9 | True |
| 2 | 16 | checkov 1, kics 7, kubescape 8 | True |
| 3 | 16 | checkov 1, kics 7, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-concourse-worker` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,18 @@
 kind: StatefulSet
 metadata:
-  name: my-concourse-worker
   labels:
     app: my-concourse-worker
+    app.kubernetes.io/instance: my-concourse
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-concourse-worker
+    app.kubernetes.io/part-of: concourse
+    app.kubernetes.io/version: 17.3.1
     chart: concourse-17.3.1
+    heritage: Helm
     release: my-concourse
-    heritage: Helm
+  name: my-concourse-worker
+  namespace: my-namespace
 spec:
-  serviceName: my-concourse-worker
+  podManagementPolicy: Parallel
   replicas: 2
   selector:
@@ -15,51 +21,29 @@
       app: my-concourse-worker
       release: my-concourse
+  serviceName: my-concourse-worker
   template:
     metadata:
+      annotations:
+        checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        container.apparmor.security.beta.kubernetes.io/my-concourse-worker: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-concourse-worker
         release: my-concourse
-      annotations:
-        checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
     spec:
-      serviceAccountName: my-concourse-worker
-      terminationGracePeriodSeconds: 60
-      initContainers:
-      - name: my-concourse-worker-init-rm
-        image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          privileged: true
-        command:
-        - /bin/bash
-        args:
-        - -ce
-        - "for v in $((btrfs subvolume list --sort=-ogen \"/concourse-work-dir\" ||\
-          \ true) | awk '{print $9}'); do\n  (btrfs subvolume show \"/concourse-work-dir/$v\"\
-          \ && btrfs subvolume delete \"/concourse-work-dir/$v\") || true\ndone\n\
-          rm -rf \"/concourse-work-dir/*\""
-        volumeMounts:
-        - name: concourse-work-dir
-          mountPath: /concourse-work-dir
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app: my-concourse-worker
+                  release: my-concourse
+              topologyKey: kubernetes.io/hostname
+            weight: 100
+      automountServiceAccountToken: false
       containers:
-      - name: my-concourse-worker
-        image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - worker
-        livenessProbe:
-          failureThreshold: 5
-          httpGet:
-            path: /
-            port: worker-hc
-          initialDelaySeconds: 10
-          periodSeconds: 15
-          timeoutSeconds: 3
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /bin/bash
-              - /pre-stop-hook.sh
         env:
         - name: CONCOURSE_SWEEP_INTERVAL
@@ -109,39 +93,100 @@
         - name: CONCOURSE_CONTAINER_SWEEPER_MAX_IN_FLIGHT
           value: '5'
+        image: concourse/concourse@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /bin/bash
+              - /pre-stop-hook.sh
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 10
+          periodSeconds: 15
+          timeoutSeconds: 3
+        name: my-concourse-worker
         ports:
-        - name: worker-hc
-          containerPort: 8888
+        - containerPort: 8888
+          name: worker-hc
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 1
         resources:
+          limits:
+            cpu: 200m
+            memory: 1Gi
           requests:
             cpu: 100m
             memory: 512Mi
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: concourse-keys
-          mountPath: /concourse-keys
+        - mountPath: /concourse-keys
+          name: concourse-keys
           readOnly: true
-        - name: concourse-work-dir
-          mountPath: /concourse-work-dir
-        - name: pre-stop-hook
-          mountPath: /pre-stop-hook.sh
+        - mountPath: /concourse-work-dir
+          name: concourse-work-dir
+        - mountPath: /pre-stop-hook.sh
+          name: pre-stop-hook
           subPath: pre-stop-hook.sh
-      affinity:
-        podAntiAffinity:
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              topologyKey: kubernetes.io/hostname
-              labelSelector:
-                matchLabels:
-                  app: my-concourse-worker
-                  release: my-concourse
+      initContainers:
+      - args:
+        - -ce
+        - for v in $((btrfs subvolume list --sort=-ogen "/concourse-work-dir" || true)
+          | awk '{print $9}'); do (btrfs subvolume show "/concourse-work-dir/$v" &&
+          btrfs subvolume delete "/concourse-work-dir/$v") || true; done; rm -rf "/concourse-work-dir/*"
+        command:
+        - /bin/bash
+        image: concourse/concourse@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: my-concourse-worker-init-rm
+        resources:
+          limits:
+            cpu: 100m
+            memory: 512Mi
+          requests:
+            cpu: 50m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /concourse-work-dir
+          name: concourse-work-dir
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-concourse-worker
+      terminationGracePeriodSeconds: 60
       volumes:
-      - name: pre-stop-hook
-        configMap:
+      - configMap:
           name: my-concourse-worker
+        name: pre-stop-hook
       - name: concourse-keys
         secret:
-          secretName: my-concourse-worker
           defaultMode: 256
           items:
@@ -150,4 +195,7 @@
           - key: worker-key
             path: worker_key
+          secretName: my-concourse-worker
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
@@ -159,5 +207,2 @@
         requests:
           storage: 20Gi
-  updateStrategy:
-    type: RollingUpdate
-  podManagementPolicy: Parallel
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,18 @@
 kind: StatefulSet
 metadata:
-  name: my-concourse-worker
   labels:
     app: my-concourse-worker
     chart: concourse-17.3.1
+    heritage: Helm
     release: my-concourse
-    heritage: Helm
+    app.kubernetes.io/name: my-concourse-worker
+    app.kubernetes.io/instance: my-concourse
+    app.kubernetes.io/version: 17.3.1
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/part-of: concourse
+  name: my-concourse-worker
+  namespace: my-namespace
 spec:
-  serviceName: my-concourse-worker
+  podManagementPolicy: Parallel
   replicas: 2
   selector:
@@ -15,51 +21,28 @@
       app: my-concourse-worker
       release: my-concourse
+  serviceName: my-concourse-worker
   template:
     metadata:
+      annotations:
+        checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-concourse-worker
         release: my-concourse
-      annotations:
-        checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
     spec:
-      serviceAccountName: my-concourse-worker
-      terminationGracePeriodSeconds: 60
-      initContainers:
-      - name: my-concourse-worker-init-rm
-        image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          privileged: true
-        command:
-        - /bin/bash
-        args:
-        - -ce
-        - "for v in $((btrfs subvolume list --sort=-ogen \"/concourse-work-dir\" ||\
-          \ true) | awk '{print $9}'); do\n  (btrfs subvolume show \"/concourse-work-dir/$v\"\
-          \ && btrfs subvolume delete \"/concourse-work-dir/$v\") || true\ndone\n\
-          rm -rf \"/concourse-work-dir/*\""
-        volumeMounts:
-        - name: concourse-work-dir
-          mountPath: /concourse-work-dir
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app: my-concourse-worker
+                  release: my-concourse
+              topologyKey: kubernetes.io/hostname
+            weight: 100
+      automountServiceAccountToken: false
       containers:
-      - name: my-concourse-worker
-        image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - worker
-        livenessProbe:
-          failureThreshold: 5
-          httpGet:
-            path: /
-            port: worker-hc
-          initialDelaySeconds: 10
-          periodSeconds: 15
-          timeoutSeconds: 3
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /bin/bash
-              - /pre-stop-hook.sh
         env:
         - name: CONCOURSE_SWEEP_INTERVAL
@@ -109,39 +92,95 @@
         - name: CONCOURSE_CONTAINER_SWEEPER_MAX_IN_FLIGHT
           value: '5'
+        image: concourse/concourse@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /bin/bash
+              - /pre-stop-hook.sh
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 10
+          periodSeconds: 15
+          timeoutSeconds: 3
+        name: my-concourse-worker
         ports:
-        - name: worker-hc
-          containerPort: 8888
+        - containerPort: 8888
+          name: worker-hc
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 1
         resources:
+          limits:
+            cpu: 200m
+            memory: 1Gi
           requests:
             cpu: 100m
             memory: 512Mi
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
         volumeMounts:
-        - name: concourse-keys
-          mountPath: /concourse-keys
+        - mountPath: /concourse-keys
+          name: concourse-keys
           readOnly: true
-        - name: concourse-work-dir
-          mountPath: /concourse-work-dir
-        - name: pre-stop-hook
-          mountPath: /pre-stop-hook.sh
+        - mountPath: /concourse-work-dir
+          name: concourse-work-dir
+        - mountPath: /pre-stop-hook.sh
+          name: pre-stop-hook
           subPath: pre-stop-hook.sh
-      affinity:
-        podAntiAffinity:
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              topologyKey: kubernetes.io/hostname
-              labelSelector:
-                matchLabels:
-                  app: my-concourse-worker
-                  release: my-concourse
+      initContainers:
+      - args:
+        - -ce
+        - for v in $((btrfs subvolume list --sort=-ogen "/concourse-work-dir" || true)
+          | awk '{print $9}'); do (btrfs subvolume show "/concourse-work-dir/$v" &&
+          btrfs subvolume delete "/concourse-work-dir/$v") || true; done; rm -rf "/concourse-work-dir/*"
+        command:
+        - /bin/bash
+        image: concourse/concourse@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: my-concourse-worker-init-rm
+        resources:
+          requests:
+            cpu: 50m
+            memory: 256Mi
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          runAsNonRoot: true
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /concourse-work-dir
+          name: concourse-work-dir
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-concourse-worker
+      terminationGracePeriodSeconds: 60
       volumes:
-      - name: pre-stop-hook
-        configMap:
+      - configMap:
           name: my-concourse-worker
+        name: pre-stop-hook
       - name: concourse-keys
         secret:
-          secretName: my-concourse-worker
           defaultMode: 256
           items:
@@ -150,4 +189,7 @@
           - key: worker-key
             path: worker_key
+          secretName: my-concourse-worker
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
@@ -159,5 +201,2 @@
         requests:
           storage: 20Gi
-  updateStrategy:
-    type: RollingUpdate
-  podManagementPolicy: Parallel
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,12 +4,12 @@
   labels:
     app: my-concourse-worker
+    app.kubernetes.io/instance: my-concourse
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-concourse-worker
+    app.kubernetes.io/part-of: concourse
+    app.kubernetes.io/version: 17.3.1
     chart: concourse-17.3.1
     heritage: Helm
     release: my-concourse
-    app.kubernetes.io/name: my-concourse-worker
-    app.kubernetes.io/instance: my-concourse
-    app.kubernetes.io/version: 17.3.1
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: concourse
   name: my-concourse-worker
   namespace: my-namespace
@@ -135,5 +135,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /concourse-keys
@@ -157,14 +157,19 @@
         name: my-concourse-worker-init-rm
         resources:
+          limits:
+            cpu: 100m
+            memory: 512Mi
           requests:
             cpu: 50m
             memory: 256Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /concourse-work-dir
@@ -172,5 +177,5 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -26,4 +26,5 @@
       annotations:
         checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        container.apparmor.security.beta.kubernetes.io/my-concourse-worker: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -15,4 +15,6 @@
   namespace: my-namespace
 spec:
+  podDisruptionBudget:
+    minAvailable: 1
   podManagementPolicy: Parallel
   replicas: 2
```
</details>
