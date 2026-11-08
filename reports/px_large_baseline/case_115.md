# case_115 · Deployment `buildermgr`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].value, $.spec.template.spec.containers[0].env[1].value (+3 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |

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
@@ -13,33 +14,26 @@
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
+          value: ghcr.io/fission/fetcher@sha256:abc123
         - name: FETCHER_IMAGE_PULL_POLICY
-          value: IfNotPresent
+          value: Always
         - name: BUILDER_IMAGE_PULL_POLICY
-          value: IfNotPresent
+          value: Always
         - name: ENABLE_ISTIO
           value: 'false'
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
@@ -80,9 +74,46 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
+        image: ghcr.io/fission/fission-bundle@sha256:abc123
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
+          runAsNonRoot: true
+          runAsUser: 10001
+          runAsGroup: 10001
+          seccompProfile:
+            type: RuntimeDefault
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+      securityContext:
+        fsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+      automountServiceAccountToken: false
       serviceAccountName: fission-buildermgr
```
