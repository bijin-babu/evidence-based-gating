# case_115 · Deployment `buildermgr`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+3 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[13].value, $.spec.template.spec.containers[0].env[14].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 3 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 15, kics 19, kubescape 23 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/buildermgr` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,8 +2,14 @@
 kind: Deployment
 metadata:
-  name: buildermgr
   labels:
+    app.kubernetes.io/instance: buildermgr
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: buildermgr
+    app.kubernetes.io/part-of: fission
+    app.kubernetes.io/version: v1.20.4
     chart: fission-all-v1.20.4
     svc: buildermgr
+  name: buildermgr
+  namespace: fission
 spec:
   replicas: 1
@@ -13,26 +19,26 @@
   template:
     metadata:
-      labels:
-        svc: buildermgr
       annotations:
-        prometheus.io/scrape: 'true'
+        container.apparmor.security.beta.kubernetes.io/buildermgr: runtime/default
         prometheus.io/path: /metrics
         prometheus.io/port: '8080'
+        prometheus.io/scrape: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: buildermgr
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: buildermgr
+        app.kubernetes.io/part-of: fission
+        app.kubernetes.io/version: v1.20.4
+        svc: buildermgr
     spec:
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
+      automountServiceAccountToken: false
       containers:
-      - name: buildermgr
-        image: ghcr.io/fission/fission-bundle:v1.20.4
-        imagePullPolicy: IfNotPresent
-        command:
-        - /fission-bundle
-        args:
+      - args:
         - --builderMgr
         - --storageSvcUrl
         - http://storagesvc.default
+        command:
+        - /fission-bundle
         env:
         - name: FETCHER_IMAGE
@@ -63,7 +69,7 @@
           value: ''
         - name: FISSION_DEFAULT_NAMESPACE
-          value: default
+          value: fission
         - name: FISSION_RESOURCE_NAMESPACES
-          value: default
+          value: fission
         - name: KUBE_CLIENT_QPS
           value: '200'
@@ -80,9 +86,43 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: fission-buildermgr
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,8 +2,14 @@
 kind: Deployment
 metadata:
-  name: buildermgr
   labels:
     chart: fission-all-v1.20.4
     svc: buildermgr
+    app.kubernetes.io/name: buildermgr
+    app.kubernetes.io/instance: buildermgr
+    app.kubernetes.io/version: v1.20.4
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/part-of: fission
+  name: buildermgr
+  namespace: fission
 spec:
   replicas: 1
@@ -13,26 +19,25 @@
   template:
     metadata:
+      annotations:
+        prometheus.io/path: /metrics
+        prometheus.io/port: '8080'
+        prometheus.io/scrape: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         svc: buildermgr
-      annotations:
-        prometheus.io/scrape: 'true'
-        prometheus.io/path: /metrics
-        prometheus.io/port: '8080'
+        app.kubernetes.io/name: buildermgr
+        app.kubernetes.io/instance: buildermgr
+        app.kubernetes.io/version: v1.20.4
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: fission
     spec:
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
+      automountServiceAccountToken: false
       containers:
-      - name: buildermgr
-        image: ghcr.io/fission/fission-bundle:v1.20.4
-        imagePullPolicy: IfNotPresent
-        command:
-        - /fission-bundle
-        args:
+      - args:
         - --builderMgr
         - --storageSvcUrl
         - http://storagesvc.default
+        command:
+        - /fission-bundle
         env:
         - name: FETCHER_IMAGE
@@ -63,7 +68,7 @@
           value: ''
         - name: FISSION_DEFAULT_NAMESPACE
-          value: default
+          value: fission
         - name: FISSION_RESOURCE_NAMESPACES
-          value: default
+          value: fission
         - name: KUBE_CLIENT_QPS
           value: '200'
@@ -80,9 +85,43 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: fission-buildermgr
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -3,11 +3,11 @@
 metadata:
   labels:
+    app.kubernetes.io/instance: buildermgr
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: buildermgr
+    app.kubernetes.io/part-of: fission
+    app.kubernetes.io/version: v1.20.4
     chart: fission-all-v1.20.4
     svc: buildermgr
-    app.kubernetes.io/name: buildermgr
-    app.kubernetes.io/instance: buildermgr
-    app.kubernetes.io/version: v1.20.4
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: fission
   name: buildermgr
   namespace: fission
@@ -20,4 +20,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/buildermgr: runtime/default
         prometheus.io/path: /metrics
         prometheus.io/port: '8080'
@@ -25,10 +26,10 @@
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: buildermgr
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: buildermgr
+        app.kubernetes.io/part-of: fission
+        app.kubernetes.io/version: v1.20.4
         svc: buildermgr
-        app.kubernetes.io/name: buildermgr
-        app.kubernetes.io/instance: buildermgr
-        app.kubernetes.io/version: v1.20.4
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/part-of: fission
     spec:
       automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
