# case_115 · Deployment `buildermgr`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,8 +2,9 @@
 kind: Deployment
 metadata:
-  name: buildermgr
   labels:
     chart: fission-all-v1.20.4
     svc: buildermgr
+  name: buildermgr
+  namespace: fission
 spec:
   replicas: 1
@@ -13,26 +14,20 @@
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
@@ -80,9 +75,41 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 10m
+            memory: 16Mi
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
       serviceAccountName: fission-buildermgr
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,8 +2,9 @@
 kind: Deployment
 metadata:
-  name: buildermgr
   labels:
     chart: fission-all-v1.20.4
     svc: buildermgr
+  name: buildermgr
+  namespace: fission
 spec:
   replicas: 1
@@ -13,26 +14,20 @@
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
@@ -80,9 +75,41 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 10m
+            memory: 16Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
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
+          initialDelaySeconds: 15
+          periodSeconds: 20
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: fission-buildermgr
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -77,8 +77,20 @@
         image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -96,16 +108,4 @@
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 15
-          periodSeconds: 20
       securityContext:
         fsGroup: 10001
```
</details>
