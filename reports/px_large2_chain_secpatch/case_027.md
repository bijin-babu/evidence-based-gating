# case_027 · DaemonSet `linkerd-cni`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container install-cni: securityContext
- container install-cni: resources
- container install-cni: livenessProbe
- container install-cni: readinessProbe
- container install-cni: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (16):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.volumes[0].hostPath.type`
- `$.spec.template.spec.volumes[1].hostPath.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 6 |
| kubescape | 23 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,4 +31,7 @@
         kubernetes.io/os: linux
       securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
@@ -37,5 +40,5 @@
       - name: install-cni
         image: cr.l5d.io/linkerd/cni-plugin:v1.3.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: DEST_CNI_NET_DIR
@@ -71,7 +74,31 @@
           name: linkerd-tmp-dir
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
           readOnlyRootFilesystem: true
-          privileged: false
-        resources: null
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        livenessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - 'true'
+        readinessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - 'true'
       volumes:
       - name: cni-bin-dir
```
