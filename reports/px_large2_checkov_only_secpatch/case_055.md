# case_055 · Deployment `my-datadog-cluster-agent`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cluster-agent: securityContext
- container cluster-agent: resources
- container cluster-agent: imagePullPolicy
- container init-volume: securityContext
- container init-volume: resources
- container init-volume: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers.length`
- `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.optional`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,4 +38,5 @@
         checksum/application_key: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
         checksum/install_info: b307dcd99630dffdd340d8bd7ef98f3ec6fca25f1fcce13d01f9f44937560bb8
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-datadog-cluster-agent
@@ -44,5 +45,5 @@
       - name: init-volume
         image: gcr.io/datadoghq/cluster-agent:7.56.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - cp
@@ -54,9 +55,28 @@
         - name: config
           mountPath: /opt/datadog-agent
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       containers:
       - name: cluster-agent
         image: gcr.io/datadoghq/cluster-agent:7.56.2
-        imagePullPolicy: IfNotPresent
-        resources: {}
+        imagePullPolicy: Always
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         ports:
         - containerPort: 5005
@@ -194,4 +214,7 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           readOnlyRootFilesystem: true
         volumeMounts:
@@ -243,2 +266,5 @@
       nodeSelector:
         kubernetes.io/os: linux
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
```
