# case_149 · Job `upgrade-crds-my-vault-secrets-operator`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,18 @@
 kind: Job
 metadata:
-  name: upgrade-crds-my-vault-secrets-operator
-  namespace: default
-  labels:
-    app.kubernetes.io/component: controller-manager
-    helm.sh/chart: vault-secrets-operator-0.8.1
-    app.kubernetes.io/name: vault-secrets-operator
-    app.kubernetes.io/instance: my-vault-secrets-operator
-    app.kubernetes.io/version: 0.8.1
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: pre-upgrade
     helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
     helm.sh/hook-weight: '99'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/component: controller-manager
+    app.kubernetes.io/instance: my-vault-secrets-operator
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vault-secrets-operator
+    app.kubernetes.io/version: 0.8.1
+    helm.sh/chart: vault-secrets-operator-0.8.1
+  name: upgrade-crds-my-vault-secrets-operator
+  namespace: my-namespace
 spec:
   backoffLimit: 5
@@ -20,17 +21,17 @@
     metadata:
       name: upgrade-crds-my-vault-secrets-operator
+      annotations:
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
     spec:
-      serviceAccountName: my-vault-secrets-operator-upgrade-crds
-      securityContext:
-        runAsNonRoot: true
+      automountServiceAccountToken: false
       containers:
-      - name: pre-upgrade-crds
-        image: hashicorp/vault-secrets-operator:0.8.1
-        imagePullPolicy: IfNotPresent
+      - command:
+        - /scripts/upgrade-crds
         env:
         - name: VSO_UPGRADE_CRDS_TIMEOUT
           value: 30s
-        command:
-        - /scripts/upgrade-crds
+        image: hashicorp/vault-secrets-operator@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: pre-upgrade-crds
         resources:
           limits:
@@ -42,3 +43,12 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+      serviceAccountName: my-vault-secrets-operator-upgrade-crds
```
