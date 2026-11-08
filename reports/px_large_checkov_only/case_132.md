# case_132 · Job `my-kyverno-scale-to-zero`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 9 | checkov 9 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,8 @@
 kind: Job
 metadata:
-  name: my-kyverno-scale-to-zero
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-delete
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
+    helm.sh/hook-weight: '100'
   labels:
     app.kubernetes.io/component: hooks
@@ -11,25 +13,26 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
-  annotations:
-    helm.sh/hook: pre-delete
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
-    helm.sh/hook-weight: '100'
+  name: my-kyverno-scale-to-zero
+  namespace: kyverno
 spec:
   backoffLimit: 2
   template:
-    metadata: null
+    metadata:
+      labels:
+        app.kubernetes.io/component: hooks
+        app.kubernetes.io/instance: my-kyverno
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: my-kyverno
+        app.kubernetes.io/version: 3.2.6
+        helm.sh/chart: kyverno-3.2.6
     spec:
-      serviceAccount: kyverno-admission-controller
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: kubectl
-        image: bitnami/kubectl:1.28.5
-        imagePullPolicy: null
-        command:
+      - command:
         - /bin/bash
         - -c
         - 'set -euo pipefail
 
-          kubectl scale -n default deployment -l app.kubernetes.io/part-of=my-kyverno
+          kubectl scale -n kyverno deployment -l app.kubernetes.io/part-of=my-kyverno
           --replicas=0
 
@@ -38,5 +41,17 @@
           kubectl delete validatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno
 
-          kubectl delete mutatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno'
+          kubectl delete mutatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno
+
+          '
+        image: bitnami/kubectl:1.28.5@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: kubectl
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -51,2 +66,9 @@
           seccompProfile:
             type: RuntimeDefault
+      restartPolicy: Never
+      securityContext:
+        fsGroup: 65534
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+      serviceAccount: kyverno-admission-controller
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,8 @@
 kind: Job
 metadata:
-  name: my-kyverno-scale-to-zero
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-delete
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
+    helm.sh/hook-weight: '100'
   labels:
     app.kubernetes.io/component: hooks
@@ -11,25 +13,30 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
-  annotations:
-    helm.sh/hook: pre-delete
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
-    helm.sh/hook-weight: '100'
+  name: my-kyverno-scale-to-zero
+  namespace: kyverno
 spec:
   backoffLimit: 2
   template:
-    metadata: null
+    metadata:
+      labels:
+        app.kubernetes.io/component: hooks
+        app.kubernetes.io/instance: my-kyverno
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: my-kyverno
+        app.kubernetes.io/version: 3.2.6
+        helm.sh/chart: kyverno-3.2.6
     spec:
-      serviceAccount: kyverno-admission-controller
-      restartPolicy: Never
+      securityContext:
+        runAsUser: 65534
+        runAsGroup: 65534
+        runAsNonRoot: true
+        fsGroup: 65534
       containers:
-      - name: kubectl
-        image: bitnami/kubectl:1.28.5
-        imagePullPolicy: null
-        command:
+      - command:
         - /bin/bash
         - -c
         - 'set -euo pipefail
 
-          kubectl scale -n default deployment -l app.kubernetes.io/part-of=my-kyverno
+          kubectl scale -n kyverno deployment -l app.kubernetes.io/part-of=my-kyverno
           --replicas=0
 
@@ -38,5 +45,10 @@
           kubectl delete validatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno
 
-          kubectl delete mutatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno'
+          kubectl delete mutatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno
+
+          '
+        image: bitnami/kubectl:1.28.5@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: kubectl
         securityContext:
           allowPrivilegeEscalation: false
@@ -51,2 +63,12 @@
           seccompProfile:
             type: RuntimeDefault
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+      restartPolicy: Never
+      serviceAccount: kyverno-admission-controller
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -27,9 +27,5 @@
         helm.sh/chart: kyverno-3.2.6
     spec:
-      securityContext:
-        runAsUser: 65534
-        runAsGroup: 65534
-        runAsNonRoot: true
-        fsGroup: 65534
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -51,4 +47,11 @@
         imagePullPolicy: Always
         name: kubectl
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,12 +66,9 @@
           seccompProfile:
             type: RuntimeDefault
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
       restartPolicy: Never
+      securityContext:
+        fsGroup: 65534
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
       serviceAccount: kyverno-admission-controller
-      automountServiceAccountToken: false
```
</details>
