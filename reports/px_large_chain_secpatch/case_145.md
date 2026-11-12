# case_145 · Deployment `my-openebs-ndm-operator`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-openebs-ndm-operator: securityContext
- container my-openebs-ndm-operator: resources
- container my-openebs-ndm-operator: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/ndm-operator
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (16):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[4].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 19 | 4 |
| kubescape | 23 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,4 +30,7 @@
         openebs.io/component-name: ndm-operator
         openebs.io/version: 3.10.0
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/ndm-operator: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-openebs
@@ -35,5 +38,5 @@
       - name: my-openebs-ndm-operator
         image: openebs/node-disk-operator:2.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -65,2 +68,24 @@
         - name: CLEANUP_JOB_IMAGE
           value: openebs/linux-utils:3.5.0
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 500Mi
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
```
