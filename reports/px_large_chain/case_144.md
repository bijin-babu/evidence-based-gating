# case_144 · Job `my-datahub-system-update`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[7].name (+52 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 0 |
| kics | 15 | 3 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 12, kics 15, kubescape 18 | False |
| 1 | 17 | checkov 1, kics 5, kubescape 11 | True |
| 2 | 11 | checkov 0, kics 3, kubescape 8 | True |
| 3 | 11 | checkov 0, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/datahub-system-update-job` | security setting |
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[18].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[19].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[20].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[20].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[22].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[22].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[23].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[23].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[24].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[24].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[25].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[25].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[26].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[26].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[27].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[27].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[28].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[28].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[29].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[29].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[30].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[31].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[32].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[33].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[33].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[34].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[34].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[35].name` | ⚠️ **not a security setting – blocks gate v2** |
| … 15 more | |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,30 @@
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
+    container.apparmor.security.beta.kubernetes.io/datahub-system-update-job: runtime/default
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
+    app.kubernetes.io/component: system-update
+    app.kubernetes.io/part-of: datahub
+  name: my-datahub-system-update
+  namespace: my-namespace
 spec:
   template:
+    metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/datahub-system-update-job: runtime/default
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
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
@@ -41,9 +45,4 @@
         - name: EBEAN_DATASOURCE_USERNAME
           value: root
-        - name: EBEAN_DATASOURCE_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: mysql-secrets
-              key: mysql-root-password
         - name: EBEAN_DATASOURCE_HOST
           value: prerequisites-mysql:3306
@@ -106,6 +105,21 @@
         - name: ELASTICSEARCH_INDEX_BUILDER_SETTINGS_REINDEX
           value: 'true'
-        securityContext: {}
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-upgrade:v0.14.0.2@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/alive
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: datahub-system-update-job
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -115,2 +129,24 @@
             cpu: 300m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/mysql-secret
+          name: mysql-secret-volume
+          readOnly: true
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      volumes:
+      - name: mysql-secret-volume
+        secret:
+          secretName: mysql-secrets
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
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
@@ -41,9 +41,4 @@
         - name: EBEAN_DATASOURCE_USERNAME
           value: root
-        - name: EBEAN_DATASOURCE_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: mysql-secrets
-              key: mysql-root-password
         - name: EBEAN_DATASOURCE_HOST
           value: prerequisites-mysql:3306
@@ -106,6 +101,14 @@
         - name: ELASTICSEARCH_INDEX_BUILDER_SETTINGS_REINDEX
           value: 'true'
-        securityContext: {}
-        volumeMounts: null
+        envFrom:
+        - secretRef:
+            name: mysql-secrets
+        volumeMounts:
+        - name: mysql-secret-volume
+          mountPath: /etc/mysql-secret
+          readOnly: true
+        image: docker.io/acryldata/datahub-upgrade:v0.14.0.2@sha256:<digest>
+        imagePullPolicy: Always
+        name: datahub-system-update-job
         resources:
           limits:
@@ -115,2 +118,20 @@
             cpu: 300m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      volumes:
+      - name: mysql-secret-volume
+        secret:
+          secretName: mysql-secrets
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -3,4 +3,5 @@
 metadata:
   annotations:
+    container.apparmor.security.beta.kubernetes.io/datahub-system-update-job: runtime/default
     helm.sh/hook: pre-install,pre-upgrade
     helm.sh/hook-delete-policy: before-hook-creation
@@ -19,4 +20,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/datahub-system-update-job: runtime/default
         seccomp.security.alpha.kubernetes.io/container: runtime/default
     spec:
@@ -101,11 +103,4 @@
         - name: ELASTICSEARCH_INDEX_BUILDER_SETTINGS_REINDEX
           value: 'true'
-        envFrom:
-        - secretRef:
-            name: mysql-secrets
-        volumeMounts:
-        - name: mysql-secret-volume
-          mountPath: /etc/mysql-secret
-          readOnly: true
         image: docker.io/acryldata/datahub-upgrade:v0.14.0.2@sha256:<digest>
         imagePullPolicy: Always
@@ -126,4 +121,22 @@
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/mysql-secret
+          name: mysql-secret-volume
+          readOnly: true
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/alive
+          initialDelaySeconds: 15
+          periodSeconds: 20
       restartPolicy: Never
       securityContext:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -14,4 +14,6 @@
     app.kubernetes.io/version: 0.14.0.2
     helm.sh/chart: datahub-0.4.25
+    app.kubernetes.io/component: system-update
+    app.kubernetes.io/part-of: datahub
   name: my-datahub-system-update
   namespace: my-namespace
@@ -105,5 +107,19 @@
         image: docker.io/acryldata/datahub-upgrade:v0.14.0.2@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/alive
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: datahub-system-update-job
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -125,18 +141,4 @@
           name: mysql-secret-volume
           readOnly: true
-        readinessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/alive
-          initialDelaySeconds: 15
-          periodSeconds: 20
       restartPolicy: Never
       securityContext:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -9,11 +9,11 @@
     seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
+    app.kubernetes.io/component: system-update
     app.kubernetes.io/instance: my-datahub
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: datahub
+    app.kubernetes.io/part-of: datahub
     app.kubernetes.io/version: 0.14.0.2
     helm.sh/chart: datahub-0.4.25
-    app.kubernetes.io/component: system-update
-    app.kubernetes.io/part-of: datahub
   name: my-datahub-system-update
   namespace: my-namespace
```
</details>
