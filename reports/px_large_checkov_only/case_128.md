# case_128 · ServiceAccount `my-cert-manager-startupapicheck`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 1 | checkov 1 | False |
| 1 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,8 +1,6 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-cert-manager-startupapicheck
-  namespace: default
   annotations:
     helm.sh/hook: post-install
@@ -11,8 +9,10 @@
   labels:
     app: startupapicheck
+    app.kubernetes.io/component: startupapicheck
+    app.kubernetes.io/instance: my-cert-manager
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: startupapicheck
-    app.kubernetes.io/instance: my-cert-manager
-    app.kubernetes.io/component: startupapicheck
     app.kubernetes.io/version: v1.15.3
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cert-manager-v1.15.3
+  name: my-cert-manager-startupapicheck
+  namespace: cert-manager
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,8 +1,6 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-cert-manager-startupapicheck
-  namespace: default
   annotations:
     helm.sh/hook: post-install
@@ -11,8 +9,10 @@
   labels:
     app: startupapicheck
+    app.kubernetes.io/component: startupapicheck
+    app.kubernetes.io/instance: my-cert-manager
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: startupapicheck
-    app.kubernetes.io/instance: my-cert-manager
-    app.kubernetes.io/component: startupapicheck
     app.kubernetes.io/version: v1.15.3
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cert-manager-v1.15.3
+  name: my-cert-manager-startupapicheck
+  namespace: cert-manager
```
</details>
