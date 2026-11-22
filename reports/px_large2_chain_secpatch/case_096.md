# case_096 · Deployment `my-prometheus-server`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container prometheus-server-configmap-reload: securityContext
- container prometheus-server-configmap-reload: resources
- container prometheus-server-configmap-reload: imagePullPolicy
- container prometheus-server: securityContext
- container prometheus-server: resources
- container prometheus-server: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/prometheus-server
- annotation container.apparmor.security.beta.kubernetes.io/prometheus-server-configmap-reload
- annotation seccomp.security.alpha.kubernetes.io/container
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.enableServiceLinks`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 3 |
| kubescape | 22 | 7 |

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
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -33,4 +33,9 @@
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/part-of: prometheus
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/prometheus-server: runtime/default
+        container.apparmor.security.beta.kubernetes.io/prometheus-server-configmap-reload: runtime/default
+        seccomp.security.alpha.kubernetes.io/container: docker/default
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       enableServiceLinks: true
@@ -39,5 +44,5 @@
       - name: prometheus-server-configmap-reload
         image: quay.io/prometheus-operator/prometheus-config-reloader:v0.76.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --watched-dir=/etc/config
@@ -64,7 +69,20 @@
           mountPath: /etc/config
           readOnly: true
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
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
@@ -102,4 +120,17 @@
           mountPath: /data
           subPath: ''
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: '1'
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
       dnsPolicy: ClusterFirst
       securityContext:
@@ -108,4 +139,6 @@
         runAsNonRoot: true
         runAsUser: 65534
+        seccompProfile:
+          type: RuntimeDefault
       terminationGracePeriodSeconds: 300
       volumes:
```
