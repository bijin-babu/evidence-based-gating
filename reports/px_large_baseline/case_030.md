# case_030 · StatefulSet `my-concourse-worker`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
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
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,13 @@
 kind: StatefulSet
 metadata:
-  name: my-concourse-worker
   labels:
     app: my-concourse-worker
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
@@ -15,51 +16,32 @@
       app: my-concourse-worker
       release: my-concourse
+  serviceName: my-concourse-worker
   template:
     metadata:
+      annotations:
+        checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -109,39 +91,86 @@
         - name: CONCOURSE_CONTAINER_SWEEPER_MAX_IN_FLIGHT
           value: '5'
+        image: concourse/concourse@sha256:<digest>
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
         resources:
           requests:
             cpu: 100m
             memory: 512Mi
+          limits:
+            cpu: 500m
+            memory: 1Gi
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          privileged: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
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
+        readinessProbe:
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 10
+          periodSeconds: 15
+          timeoutSeconds: 3
+      initContainers:
+      - args:
+        - -ce
+        - "for v in $((btrfs subvolume list --sort=-ogen \"/concourse-work-dir\" ||\
+          \ true) | awk '{print $9}'); do\n  (btrfs subvolume show \"/concourse-work-dir/$v\"\
+          \ && btrfs subvolume delete \"/concourse-work-dir/$v\") || true\ndone\n\
+          rm -rf \"/concourse-work-dir/*\""
+        command:
+        - /bin/bash
+        image: concourse/concourse@sha256:<digest>
+        imagePullPolicy: Always
+        name: my-concourse-worker-init-rm
+        securityContext:
+          privileged: false
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            cpu: 50m
+            memory: 256Mi
+        volumeMounts:
+        - mountPath: /concourse-work-dir
+          name: concourse-work-dir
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
@@ -150,4 +179,8 @@
           - key: worker-key
             path: worker_key
+          secretName: my-concourse-worker
+      automountServiceAccountToken: false
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
@@ -159,5 +192,2 @@
         requests:
           storage: 20Gi
-  updateStrategy:
-    type: RollingUpdate
-  podManagementPolicy: Parallel
```
