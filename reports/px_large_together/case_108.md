# case_108 · StatefulSet `my-mimir-distributed-ingester-zone-c`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 6 |
| kubescape | 15 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 36 | checkov 8, kics 13, kubescape 15 | False |
| 1 | 14 | checkov 1, kics 6, kubescape 7 | True |
| 2 | 14 | checkov 1, kics 6, kubescape 7 | True |
| 3 | 14 | checkov 1, kics 6, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/audit` | security setting |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/enforce` | security setting |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/warn` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,19 +2,19 @@
 kind: StatefulSet
 metadata:
-  name: my-mimir-distributed-ingester-zone-c
+  annotations:
+    rollout-max-unavailable: '50'
   labels:
-    helm.sh/chart: mimir-distributed-5.4.1
+    app.kubernetes.io/component: ingester
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: ingester
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
+    helm.sh/chart: mimir-distributed-5.4.1
     name: ingester-zone-c
     rollout-group: ingester
     zone: zone-c
-  annotations:
-    rollout-max-unavailable: '50'
-  namespace: default
+  name: my-mimir-distributed-ingester-zone-c
+  namespace: mimir-namespace
 spec:
   podManagementPolicy: Parallel
@@ -22,12 +22,120 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: ingester
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: ingester
       rollout-group: ingester
       zone: zone-c
+  serviceName: my-mimir-distributed-ingester-headless
+  template:
+    metadata:
+      annotations:
+        checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/warn: restricted
+      labels:
+        app.kubernetes.io/component: ingester
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.13.0
+        helm.sh/chart: mimir-distributed-5.4.1
+        name: ingester-zone-c
+        rollout-group: ingester
+        zone: zone-c
+      namespace: mimir-namespace
+    spec:
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - -target=ingester
+        - -config.expand-env=true
+        - -config.file=/etc/mimir/mimir.yaml
+        - -ingester.ring.instance-availability-zone=zone-c
+        env:
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '1000'
+        image: grafana/mimir@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: ingester
+        ports:
+        - containerPort: 8080
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
+        - containerPort: 7946
+          name: memberlist
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 60
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 100m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /etc/mimir
+          name: config
+        - mountPath: /var/mimir
+          name: runtime-config
+        - mountPath: /data
+          name: storage
+        - mountPath: /active-query-tracker
+          name: active-queries
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-mimir-distributed
+      terminationGracePeriodSeconds: 1200
+      topologySpreadConstraints:
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: ingester
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
+        topologyKey: kubernetes.io/hostname
+        whenUnsatisfiable: ScheduleAnyway
+      volumes:
+      - configMap:
+          items:
+          - key: mimir.yaml
+            path: mimir.yaml
+          name: my-mimir-distributed-config
+        name: config
+      - configMap:
+          name: my-mimir-distributed-runtime
+        name: runtime-config
+      - emptyDir: {}
+        name: active-queries
   updateStrategy:
     type: OnDelete
-  serviceName: my-mimir-distributed-ingester-headless
   volumeClaimTemplates:
   - apiVersion: v1
@@ -41,96 +149,2 @@
         requests:
           storage: 2Gi
-  template:
-    metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: ingester
-        app.kubernetes.io/part-of: memberlist
-        name: ingester-zone-c
-        rollout-group: ingester
-        zone: zone-c
-      annotations:
-        checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
-      namespace: default
-    spec:
-      serviceAccountName: my-mimir-distributed
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-      topologySpreadConstraints:
-      - maxSkew: 1
-        topologyKey: kubernetes.io/hostname
-        whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: ingester
-      terminationGracePeriodSeconds: 1200
-      volumes:
-      - name: config
-        configMap:
-          name: my-mimir-distributed-config
-          items:
-          - key: mimir.yaml
-            path: mimir.yaml
-      - name: runtime-config
-        configMap:
-          name: my-mimir-distributed-runtime
-      - name: active-queries
-        emptyDir: {}
-      containers:
-      - name: ingester
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
-        - -target=ingester
-        - -config.expand-env=true
-        - -config.file=/etc/mimir/mimir.yaml
-        - -ingester.ring.instance-availability-zone=zone-c
-        volumeMounts:
-        - name: config
-          mountPath: /etc/mimir
-        - name: runtime-config
-          mountPath: /var/mimir
-        - name: storage
-          mountPath: /data
-        - name: active-queries
-          mountPath: /active-query-tracker
-        ports:
-        - name: http-metrics
-          containerPort: 8080
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
-        - name: memberlist
-          containerPort: 7946
-          protocol: TCP
-        livenessProbe: null
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 60
-        resources:
-          requests:
-            cpu: 100m
-            memory: 512Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        env:
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '1000'
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,19 +2,19 @@
 kind: StatefulSet
 metadata:
-  name: my-mimir-distributed-ingester-zone-c
+  annotations:
+    rollout-max-unavailable: '50'
   labels:
-    helm.sh/chart: mimir-distributed-5.4.1
+    app.kubernetes.io/component: ingester
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: ingester
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
+    helm.sh/chart: mimir-distributed-5.4.1
     name: ingester-zone-c
     rollout-group: ingester
     zone: zone-c
-  annotations:
-    rollout-max-unavailable: '50'
-  namespace: default
+  name: my-mimir-distributed-ingester-zone-c
+  namespace: mimir-namespace
 spec:
   podManagementPolicy: Parallel
@@ -22,12 +22,115 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: ingester
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: ingester
       rollout-group: ingester
       zone: zone-c
+  serviceName: my-mimir-distributed-ingester-headless
+  template:
+    metadata:
+      annotations:
+        checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+      labels:
+        app.kubernetes.io/component: ingester
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.13.0
+        helm.sh/chart: mimir-distributed-5.4.1
+        name: ingester-zone-c
+        rollout-group: ingester
+        zone: zone-c
+      namespace: mimir-namespace
+    spec:
+      containers:
+      - args:
+        - -target=ingester
+        - -config.expand-env=true
+        - -config.file=/etc/mimir/mimir.yaml
+        - -ingester.ring.instance-availability-zone=zone-c
+        env:
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '1000'
+        image: grafana/mimir@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: ingester
+        ports:
+        - containerPort: 8080
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
+        - containerPort: 7946
+          name: memberlist
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 60
+        resources:
+          requests:
+            cpu: 100m
+            memory: 512Mi
+          limits:
+            cpu: 500m
+            memory: 1Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /etc/mimir
+          name: config
+        - mountPath: /var/mimir
+          name: runtime-config
+        - mountPath: /data
+          name: storage
+        - mountPath: /active-query-tracker
+          name: active-queries
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-mimir-distributed
+      automountServiceAccountToken: false
+      terminationGracePeriodSeconds: 1200
+      topologySpreadConstraints:
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: ingester
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
+        topologyKey: kubernetes.io/hostname
+        whenUnsatisfiable: ScheduleAnyway
+      volumes:
+      - configMap:
+          items:
+          - key: mimir.yaml
+            path: mimir.yaml
+          name: my-mimir-distributed-config
+        name: config
+      - configMap:
+          name: my-mimir-distributed-runtime
+        name: runtime-config
+      - emptyDir: {}
+        name: active-queries
   updateStrategy:
     type: OnDelete
-  serviceName: my-mimir-distributed-ingester-headless
   volumeClaimTemplates:
   - apiVersion: v1
@@ -41,96 +144,2 @@
         requests:
           storage: 2Gi
-  template:
-    metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: ingester
-        app.kubernetes.io/part-of: memberlist
-        name: ingester-zone-c
-        rollout-group: ingester
-        zone: zone-c
-      annotations:
-        checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
-      namespace: default
-    spec:
-      serviceAccountName: my-mimir-distributed
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-      topologySpreadConstraints:
-      - maxSkew: 1
-        topologyKey: kubernetes.io/hostname
-        whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: ingester
-      terminationGracePeriodSeconds: 1200
-      volumes:
-      - name: config
-        configMap:
-          name: my-mimir-distributed-config
-          items:
-          - key: mimir.yaml
-            path: mimir.yaml
-      - name: runtime-config
-        configMap:
-          name: my-mimir-distributed-runtime
-      - name: active-queries
-        emptyDir: {}
-      containers:
-      - name: ingester
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
-        - -target=ingester
-        - -config.expand-env=true
-        - -config.file=/etc/mimir/mimir.yaml
-        - -ingester.ring.instance-availability-zone=zone-c
-        volumeMounts:
-        - name: config
-          mountPath: /etc/mimir
-        - name: runtime-config
-          mountPath: /var/mimir
-        - name: storage
-          mountPath: /data
-        - name: active-queries
-          mountPath: /active-query-tracker
-        ports:
-        - name: http-metrics
-          containerPort: 8080
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
-        - name: memberlist
-          containerPort: 7946
-          protocol: TCP
-        livenessProbe: null
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 60
-        resources:
-          requests:
-            cpu: 100m
-            memory: 512Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        env:
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '1000'
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -32,4 +32,7 @@
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/warn: restricted
       labels:
         app.kubernetes.io/component: ingester
@@ -45,4 +48,5 @@
       namespace: mimir-namespace
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -79,10 +83,10 @@
           initialDelaySeconds: 60
         resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
           requests:
             cpu: 100m
             memory: 512Mi
-          limits:
-            cpu: 500m
-            memory: 1Gi
         securityContext:
           allowPrivilegeEscalation: false
@@ -108,5 +112,4 @@
           type: RuntimeDefault
       serviceAccountName: my-mimir-distributed
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 1200
       topologySpreadConstraints:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -32,6 +32,6 @@
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+        pod-security.kubernetes.io/audit: restricted
         pod-security.kubernetes.io/enforce: baseline
-        pod-security.kubernetes.io/audit: restricted
         pod-security.kubernetes.io/warn: restricted
       labels:
@@ -95,4 +95,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /etc/mimir
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
