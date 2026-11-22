# case_072 · Deployment `my-verdaccio`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container verdaccio: securityContext
- container verdaccio: resources
- container verdaccio: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,4 +25,5 @@
         checksum/config: 537e1efe866e2711aaa2db1425b8f7295a9a91a31d207952c17ff13ce0e9e53e
         checksum/htpasswd-secret: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         helm.sh/chart: verdaccio-4.17.0
@@ -36,8 +37,10 @@
       securityContext:
         fsGroup: 101
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: verdaccio
         image: verdaccio/verdaccio:5.31.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - containerPort: 4873
@@ -52,5 +55,10 @@
             port: http
         securityContext:
+          allowPrivilegeEscalation: false
           runAsUser: 10001
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
         - mountPath: /verdaccio/storage
@@ -63,4 +71,11 @@
         - name: VERDACCIO_PORT
           value: '4873'
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       volumes:
       - name: config
@@ -70,2 +85,3 @@
         persistentVolumeClaim:
           claimName: my-verdaccio
+      automountServiceAccountToken: false
```
