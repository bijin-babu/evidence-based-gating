# case_014 · Deployment `my-sentry-metrics-consumer`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container sentry-metrics-consumer: securityContext
- container sentry-metrics-consumer: resources
- container sentry-metrics-consumer: readinessProbe
- container sentry-metrics-consumer: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.containers[0].volumeMounts[0].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[0].name`
- `$.spec.template.spec.containers[0].volumeMounts[1].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[1].name`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.volumes.length`
- `$.spec.template.spec.volumes[1].emptyDir`
- `$.spec.template.spec.volumes[1].name`
- `$.spec.template.spec.volumes[1].secret`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 2 |
| kics | 21 | 6 |
| kubescape | 23 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,5 @@
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
         checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-sentry
@@ -37,5 +38,5 @@
       - name: sentry-metrics-consumer
         image: getsentry/sentry:24.7.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sentry
@@ -87,5 +88,26 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
       volumes:
       - name: config
@@ -94,2 +116,6 @@
       - name: sentry-data
         emptyDir: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      automountServiceAccountToken: false
```
