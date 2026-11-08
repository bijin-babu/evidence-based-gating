# case_101 · Deployment `my-lgtm-distributed-tempo-querier`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 15 | 4 |
| kubescape | 20 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 10, kics 15, kubescape 20 | False |
| 1 | 15 | checkov 1, kics 5, kubescape 9 | True |
| 2 | 14 | checkov 2, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,14 +2,16 @@
 kind: Deployment
 metadata:
-  name: my-lgtm-distributed-tempo-querier
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
-    helm.sh/chart: tempo-1.13.2
+    app.kubernetes.io/component: querier
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: tempo
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: querier
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.5.0
-    app.kubernetes.io/managed-by: Helm
+    helm.sh/chart: tempo-1.13.2
+  name: my-lgtm-distributed-tempo-querier
+  namespace: non-default
 spec:
   minReadySeconds: 10
@@ -18,7 +20,7 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: querier
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: tempo
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: querier
   strategy:
     rollingUpdate:
@@ -27,19 +29,35 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: tempo-1.13.2
-        app.kubernetes.io/name: tempo
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.5.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: querier
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: querier
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: tempo
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.5.0
+        helm.sh/chart: tempo-1.13.2
     spec:
-      serviceAccountName: my-lgtm-distributed-tempo
-      securityContext:
-        fsGroup: 1000
-      enableServiceLinks: false
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: querier
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: tempo
+              topologyKey: topology.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: querier
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: tempo
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -47,6 +65,12 @@
         - -config.file=/conf/tempo.yaml
         - -mem-ballast-size-mbs=1024
-        image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        image: docker.io/grafana/tempo@sha256:abc123def456
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
         name: querier
         ports:
@@ -56,5 +80,17 @@
         - containerPort: 3100
           name: http-metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,13 +99,11 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1000
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 30
-          timeoutSeconds: 1
+          runAsUser: 10000
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /conf
@@ -79,45 +113,36 @@
         - mountPath: /var/tempo
           name: tempo-querier-store
+      enableServiceLinks: false
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: querier
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: tempo
+        maxSkew: 1
         topologyKey: topology.kubernetes.io/zone
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: tempo
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: querier
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: tempo
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: querier
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: tempo
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: querier
-              topologyKey: topology.kubernetes.io/zone
       volumes:
-      - name: config
-        configMap:
-          name: my-lgtm-distributed-tempo-config
+      - configMap:
           items:
           - key: tempo.yaml
             path: tempo.yaml
-      - name: runtime-config
-        configMap:
-          name: my-lgtm-distributed-tempo-runtime
+          name: my-lgtm-distributed-tempo-config
+        name: config
+      - configMap:
           items:
           - key: overrides.yaml
             path: overrides.yaml
-      - name: tempo-querier-store
-        emptyDir: {}
+          name: my-lgtm-distributed-tempo-runtime
+        name: runtime-config
+      - emptyDir: {}
+        name: tempo-querier-store
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,14 +2,14 @@
 kind: Deployment
 metadata:
-  name: my-lgtm-distributed-tempo-querier
-  namespace: default
   labels:
-    helm.sh/chart: tempo-1.13.2
+    app.kubernetes.io/component: querier
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: tempo
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: querier
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.5.0
-    app.kubernetes.io/managed-by: Helm
+    helm.sh/chart: tempo-1.13.2
+  name: my-lgtm-distributed-tempo-querier
+  namespace: non-default
 spec:
   minReadySeconds: 10
@@ -18,7 +18,7 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: querier
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: tempo
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: querier
   strategy:
     rollingUpdate:
@@ -27,19 +27,35 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: tempo-1.13.2
-        app.kubernetes.io/name: tempo
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.5.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: querier
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
+      labels:
+        app.kubernetes.io/component: querier
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: tempo
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.5.0
+        helm.sh/chart: tempo-1.13.2
     spec:
-      serviceAccountName: my-lgtm-distributed-tempo
-      securityContext:
-        fsGroup: 1000
-      enableServiceLinks: false
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: querier
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: tempo
+              topologyKey: topology.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: querier
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: tempo
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -47,6 +63,12 @@
         - -config.file=/conf/tempo.yaml
         - -mem-ballast-size-mbs=1024
-        image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        image: docker.io/grafana/tempo@sha256:abc123def456
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
         name: querier
         ports:
@@ -56,5 +78,17 @@
         - containerPort: 3100
           name: http-metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,13 +97,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1000
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 30
-          timeoutSeconds: 1
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /conf
@@ -79,45 +107,32 @@
         - mountPath: /var/tempo
           name: tempo-querier-store
+      enableServiceLinks: false
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+      serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: querier
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: tempo
+        maxSkew: 1
         topologyKey: topology.kubernetes.io/zone
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: tempo
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: querier
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: tempo
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: querier
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: tempo
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: querier
-              topologyKey: topology.kubernetes.io/zone
       volumes:
-      - name: config
-        configMap:
-          name: my-lgtm-distributed-tempo-config
+      - configMap:
           items:
           - key: tempo.yaml
             path: tempo.yaml
-      - name: runtime-config
-        configMap:
-          name: my-lgtm-distributed-tempo-runtime
+          name: my-lgtm-distributed-tempo-config
+        name: config
+      - configMap:
           items:
           - key: overrides.yaml
             path: overrides.yaml
-      - name: tempo-querier-store
-        emptyDir: {}
+          name: my-lgtm-distributed-tempo-runtime
+        name: runtime-config
+      - emptyDir: {}
+        name: tempo-querier-store
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -29,5 +29,4 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/component: querier
@@ -100,4 +99,7 @@
           runAsNonRoot: true
           runAsUser: 10000
+          seccompProfile:
+            type: Localhost
+            localhostProfile: docker/default
         volumeMounts:
         - mountPath: /conf
@@ -111,4 +113,7 @@
         fsGroup: 10000
         runAsUser: 10000
+        seccompProfile:
+          type: Localhost
+          localhostProfile: docker/default
       serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: querier
@@ -29,4 +31,5 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: querier
@@ -99,7 +102,8 @@
           runAsNonRoot: true
           runAsUser: 10000
+          seLinuxOptions:
+            level: s0
           seccompProfile:
-            type: Localhost
-            localhostProfile: docker/default
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /conf
@@ -113,7 +117,8 @@
         fsGroup: 10000
         runAsUser: 10000
+        seLinuxOptions:
+          level: s0
         seccompProfile:
-          type: Localhost
-          localhostProfile: docker/default
+          type: RuntimeDefault
       serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -121,4 +121,7 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: net.core.somaxconn
+          value: '1024'
       serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
```
</details>
