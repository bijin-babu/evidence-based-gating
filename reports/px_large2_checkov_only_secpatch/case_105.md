# case_105 · StatefulSet `my-plane-ce-pgdb-wl`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-plane-ce-pgdb: securityContext
- container my-plane-ce-pgdb: resources
- container my-plane-ce-pgdb: livenessProbe
- container my-plane-ce-pgdb: readinessProbe
- container my-plane-ce-pgdb: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom.length`
- `$.spec.template.spec.containers[0].stdin`
- `$.spec.template.spec.containers[0].tty`
- `$.spec.template.spec.serviceAccount`
- `$.spec.template.spec.volumes`
- `$.spec.volumeClaimTemplates[0].metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 21 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -13,8 +13,10 @@
       labels:
         app.name: default-my-plane-ce-pgdb
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       containers:
       - image: postgres:15.5-alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: my-plane-ce-pgdb
         stdin: true
@@ -34,6 +36,42 @@
           name: pvc-my-plane-ce-pgdb-vol
           subPath: ''
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 1
+            memory: 1Gi
+          requests:
+            cpu: 500m
+            memory: 512Mi
+        livenessProbe:
+          exec:
+            command:
+            - pg_isready
+            - -U
+            - postgres
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        readinessProbe:
+          exec:
+            command:
+            - pg_isready
+            - -U
+            - postgres
+          initialDelaySeconds: 10
+          periodSeconds: 10
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - apiVersion: v1
```
