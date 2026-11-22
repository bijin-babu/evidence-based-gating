# case_096 · Deployment `my-prometheus-server`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container prometheus-server-configmap-reload: securityContext
- container prometheus-server-configmap-reload: resources
- container prometheus-server-configmap-reload: imagePullPolicy
- container prometheus-server: securityContext
- container prometheus-server: resources
- container prometheus-server: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].resources` | security setting |
| `$.spec.template.spec.containers[1].securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -33,4 +33,6 @@
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/part-of: prometheus
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       enableServiceLinks: true
@@ -39,5 +41,5 @@
       - name: prometheus-server-configmap-reload
         image: quay.io/prometheus-operator/prometheus-config-reloader:v0.76.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --watched-dir=/etc/config
@@ -64,7 +66,22 @@
           mountPath: /etc/config
           readOnly: true
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
       - name: prometheus-server
         image: quay.io/prometheus/prometheus:v2.54.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --storage.tsdb.retention.time=15d
@@ -102,4 +119,19 @@
           mountPath: /data
           subPath: ''
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+        resources:
+          limits:
+            cpu: '1'
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
       dnsPolicy: ClusterFirst
       securityContext:
```
