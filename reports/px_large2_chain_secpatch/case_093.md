# case_093 · Deployment `my-kubed`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kubed: securityContext
- container kubed: resources
- container kubed: livenessProbe
- container kubed: readinessProbe
- container kubed: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.annotations.container.security.alpha.kubernetes.io/kubed`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.volumes[2].secret.defaultMode`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 21 | 4 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,11 +23,19 @@
       annotations:
         checksum/apiregistration.yaml: 86bc02880feacd765336f82085349ce1ad013c5d825047569ec1439362c66944
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       serviceAccountName: my-kubed
       containers:
       - name: kubed
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: appscode/kubed:v0.13.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - run
@@ -42,5 +50,11 @@
         ports:
         - containerPort: 8443
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - name: config
@@ -50,4 +64,16 @@
         - mountPath: /var/serving-cert
           name: serving-cert
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 30
+          periodSeconds: 10
       volumes:
       - name: config
@@ -62,2 +88,7 @@
       securityContext:
         fsGroup: 65535
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
```
