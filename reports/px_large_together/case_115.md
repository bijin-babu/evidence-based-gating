# case_115 · Deployment `buildermgr`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].value, $.spec.template.spec.containers[0].env[13].value (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 4 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 15, kics 19, kubescape 23 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -13,29 +14,23 @@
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
-          value: fission/fetcher:v1.20.4
+          value: ghcr.io/fission/fetcher@sha256:<IMAGE_DIGEST>
         - name: FETCHER_IMAGE_PULL_POLICY
           value: IfNotPresent
@@ -63,7 +58,7 @@
           value: ''
         - name: FISSION_DEFAULT_NAMESPACE
-          value: default
+          value: fission
         - name: FISSION_RESOURCE_NAMESPACES
-          value: default
+          value: fission
         - name: KUBE_CLIENT_QPS
           value: '200'
@@ -80,9 +75,43 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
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
@@ -13,29 +14,22 @@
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
-          value: fission/fetcher:v1.20.4
+          value: ghcr.io/fission/fetcher@sha256:<IMAGE_DIGEST>
         - name: FETCHER_IMAGE_PULL_POLICY
           value: IfNotPresent
@@ -63,7 +57,7 @@
           value: ''
         - name: FISSION_DEFAULT_NAMESPACE
-          value: default
+          value: fission
         - name: FISSION_RESOURCE_NAMESPACES
-          value: default
+          value: fission
         - name: KUBE_CLIENT_QPS
           value: '200'
@@ -80,9 +74,44 @@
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
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 10
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: fission-buildermgr
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -22,4 +22,5 @@
         svc: buildermgr
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -76,8 +77,20 @@
         image: ghcr.io/fission/fission-bundle@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 10
         name: buildermgr
         ports:
         - containerPort: 8080
           name: metrics
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 10
         resources:
           limits:
@@ -95,16 +108,4 @@
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 10
       securityContext:
         fsGroup: 10001
@@ -115,3 +116,2 @@
           type: RuntimeDefault
       serviceAccountName: fission-buildermgr
-      automountServiceAccountToken: false
```
</details>
