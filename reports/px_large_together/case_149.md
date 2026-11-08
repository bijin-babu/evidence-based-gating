# case_149 · Job `upgrade-crds-my-vault-secrets-operator`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 4 |
| kubescape | 17 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 40 | checkov 10, kics 13, kubescape 17 | False |
| 1 | 20 | checkov 2, kics 5, kubescape 13 | True |
| 2 | 16 | checkov 1, kics 4, kubescape 11 | True |
| 3 | 16 | checkov 1, kics 4, kubescape 11 | False |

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
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,36 @@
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
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
       name: upgrade-crds-my-vault-secrets-operator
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
+        image: hashicorp/vault-secrets-operator@sha256:<digest>
+        imagePullPolicy: Always
+        name: pre-upgrade-crds
         resources:
           limits:
@@ -42,3 +43,17 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-vault-secrets-operator-upgrade-crds
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,35 +2,35 @@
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
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
       name: upgrade-crds-my-vault-secrets-operator
     spec:
-      serviceAccountName: my-vault-secrets-operator-upgrade-crds
-      securityContext:
-        runAsNonRoot: true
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
+        image: hashicorp/vault-secrets-operator@sha256:<digest>
+        imagePullPolicy: Always
+        name: pre-upgrade-crds
         resources:
           limits:
@@ -42,3 +42,14 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
+          runAsNonRoot: true
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      automountServiceAccountToken: false
+      serviceAccountName: my-vault-secrets-operator-upgrade-crds
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,4 +24,5 @@
       name: upgrade-crds-my-vault-secrets-operator
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -46,10 +47,13 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
           runAsUser: 10000
-          runAsNonRoot: true
+          seccompProfile:
+            type: RuntimeDefault
       restartPolicy: Never
       securityContext:
         runAsNonRoot: true
         runAsUser: 10000
-      automountServiceAccountToken: false
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-vault-secrets-operator-upgrade-crds
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
