# case_017 · Deployment `my-nfs-subdir-external-provisioner`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container nfs-subdir-external-provisioner: securityContext
- container nfs-subdir-external-provisioner: resources
- container nfs-subdir-external-provisioner: livenessProbe
- container nfs-subdir-external-provisioner: readinessProbe
- container nfs-subdir-external-provisioner: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.volumes[0].nfs.server`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 25 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,5 +18,6 @@
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: nfs-subdir-external-provisioner
@@ -24,10 +25,21 @@
     spec:
       serviceAccountName: my-nfs-subdir-external-provisioner
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       containers:
       - name: nfs-subdir-external-provisioner
         image: registry.k8s.io/sig-storage/nfs-subdir-external-provisioner:v4.0.2
-        imagePullPolicy: IfNotPresent
-        securityContext: {}
+        imagePullPolicy: Always
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - name: nfs-subdir-external-provisioner-root
@@ -40,4 +52,23 @@
         - name: NFS_PATH
           value: /nfs-storage
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
       volumes:
       - name: nfs-subdir-external-provisioner-root
```
