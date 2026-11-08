# case_144 · Job `my-datahub-system-update`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,26 @@
 kind: Job
 metadata:
-  name: my-datahub-system-update
-  labels:
-    helm.sh/chart: datahub-0.4.25
-    app.kubernetes.io/name: datahub
-    app.kubernetes.io/instance: my-datahub
-    app.kubernetes.io/version: 0.14.0.2
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: pre-install,pre-upgrade
     helm.sh/hook-delete-policy: before-hook-creation
     helm.sh/hook-weight: '-4'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-datahub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: datahub
+    app.kubernetes.io/version: 0.14.0.2
+    helm.sh/chart: datahub-0.4.25
+  name: my-datahub-system-update
+  namespace: my-namespace
 spec:
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      volumes: null
-      restartPolicy: Never
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: datahub-system-update-job
-        image: docker.io/acryldata/datahub-upgrade:v0.14.0.2
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -u
         - SystemUpdate
@@ -44,6 +44,6 @@
           valueFrom:
             secretKeyRef:
+              key: mysql-root-password
               name: mysql-secrets
-              key: mysql-root-password
         - name: EBEAN_DATASOURCE_HOST
           value: prerequisites-mysql:3306
@@ -106,6 +106,7 @@
         - name: ELASTICSEARCH_INDEX_BUILDER_SETTINGS_REINDEX
           value: 'true'
-        securityContext: {}
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-upgrade:v0.14.0.2@sha256:<digest>
+        imagePullPolicy: Always
+        name: datahub-system-update-job
         resources:
           limits:
@@ -115,2 +116,26 @@
             cpu: 300m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - name: mysql-root-password
+          mountPath: /etc/secrets/mysql-root-password
+          subPath: mysql-root-password
+          readOnly: true
+      restartPolicy: Never
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+      volumes:
+      - name: mysql-secrets
+        secret:
+          secretName: mysql-secrets
+          items:
+          - key: mysql-root-password
+            path: mysql-root-password
```
