# case_018 · ServiceAccount `my-prometheus-cloudwatch-exporter`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 2 | 1 |
| kubescape | 0 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 3 | checkov 1, kics 2, kubescape 0 | False |
| 1 | 1 | checkov 0, kics 1, kubescape 0 | True |
| 2 | 1 | checkov 0, kics 1, kubescape 0 | False |

## What changed

| Path | Type |
|---|---|
| `$.automountServiceAccountToken` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,11 +1,11 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
   name: my-prometheus-cloudwatch-exporter
-  namespace: default
+  namespace: prometheus-cloudwatch
   labels:
     app: prometheus-cloudwatch-exporter
     chart: prometheus-cloudwatch-exporter-0.25.3
+    heritage: Helm
     release: my-prometheus-cloudwatch-exporter
-    heritage: Helm
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,11 +1,11 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-prometheus-cloudwatch-exporter
-  namespace: default
   labels:
     app: prometheus-cloudwatch-exporter
     chart: prometheus-cloudwatch-exporter-0.25.3
+    heritage: Helm
     release: my-prometheus-cloudwatch-exporter
-    heritage: Helm
+  name: my-prometheus-cloudwatch-exporter
+  namespace: prometheus-cloudwatch
+automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,4 +2,6 @@
 kind: ServiceAccount
 metadata:
+  name: my-prometheus-cloudwatch-exporter
+  namespace: prometheus-cloudwatch
   labels:
     app: prometheus-cloudwatch-exporter
@@ -7,5 +9,3 @@
     heritage: Helm
     release: my-prometheus-cloudwatch-exporter
-  name: my-prometheus-cloudwatch-exporter
-  namespace: prometheus-cloudwatch
 automountServiceAccountToken: false
```
</details>
