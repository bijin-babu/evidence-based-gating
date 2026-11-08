# case_004 · Job `post-delete-my-kibana-kibana`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata, $.spec.template.spec.serviceAccount<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 serviceAccountName changed: $.spec.template.spec.serviceAccountName<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 0 |
| kics | 20 | 4 |
| kubescape | 26 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 18, kics 20, kubescape 26 | False |
| 1 | 18 | checkov 1, kics 5, kubescape 12 | True |
| 2 | 15 | checkov 0, kics 4, kubescape 11 | True |
| 3 | 15 | checkov 0, kics 4, kubescape 11 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.serviceAccount` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,77 @@
 kind: Job
 metadata:
-  name: post-delete-my-kibana-kibana
-  labels:
-    app: kibana
-    release: my-kibana
-    heritage: Helm
   annotations:
     helm.sh/hook: post-delete
     helm.sh/hook-delete-policy: hook-succeeded
+  labels:
+    app: kibana
+    app.kubernetes.io/instance: my-kibana
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kibana
+    app.kubernetes.io/version: 7.x.x
+    heritage: Helm
+    release: my-kibana
+  name: post-delete-my-kibana-kibana
+  namespace: my-namespace
 spec:
   backoffLimit: 3
   template:
+    metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/clean-kibana-token: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: clean-kibana-token
-        image: docker.elastic.co/kibana/kibana:8.5.1
-        imagePullPolicy: IfNotPresent
+      - args:
+        - /usr/share/kibana/helm-scripts/manage-es-token.js
+        - clean
         command:
         - /usr/share/kibana/node/bin/node
-        args:
-        - /usr/share/kibana/helm-scripts/manage-es-token.js
-        - clean
         env:
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              name: elasticsearch-master-credentials
-              key: username
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: elasticsearch-master-credentials
-              key: password
         - name: ELASTICSEARCH_SSL_CERTIFICATEAUTHORITIES
           value: /usr/share/kibana/config/certs/ca.crt
+        image: docker.elastic.co/kibana/kibana@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65532
         volumeMounts:
-        - name: elasticsearch-certs
-          mountPath: /usr/share/kibana/config/certs
+        - mountPath: /usr/share/kibana/config/certs
+          name: elasticsearch-certs
           readOnly: true
-        - name: kibana-helm-scripts
-          mountPath: /usr/share/kibana/helm-scripts
-      serviceAccount: post-delete-my-kibana-kibana
+        - mountPath: /usr/share/kibana/helm-scripts
+          name: kibana-helm-scripts
+        - mountPath: /usr/share/kibana/config/secrets
+          name: elasticsearch-credentials
+          readOnly: true
+        - mountPath: /usr/share/kibana/config/secrets/username
+          name: elasticsearch-credentials
+          readOnly: true
+          subPath: username
+        - mountPath: /usr/share/kibana/config/secrets/password
+          name: elasticsearch-credentials
+          readOnly: true
+          subPath: password
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65532
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: post-delete-my-kibana-kibana
       volumes:
       - name: elasticsearch-certs
@@ -50,4 +81,7 @@
       - name: kibana-helm-scripts
         configMap:
+          defaultMode: 493
           name: my-kibana-kibana-helm-scripts
-          defaultMode: 493
+      - name: elasticsearch-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,52 +2,87 @@
 kind: Job
 metadata:
-  name: post-delete-my-kibana-kibana
-  labels:
-    app: kibana
-    release: my-kibana
-    heritage: Helm
   annotations:
     helm.sh/hook: post-delete
     helm.sh/hook-delete-policy: hook-succeeded
+  labels:
+    app: kibana
+    heritage: Helm
+    release: my-kibana
+    app.kubernetes.io/name: kibana
+    app.kubernetes.io/instance: my-kibana
+    app.kubernetes.io/version: 7.x.x
+    app.kubernetes.io/managed-by: Helm
+  name: post-delete-my-kibana-kibana
+  namespace: my-namespace
 spec:
   backoffLimit: 3
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: clean-kibana-token
-        image: docker.elastic.co/kibana/kibana:8.5.1
-        imagePullPolicy: IfNotPresent
+      - args:
+        - /usr/share/kibana/helm-scripts/manage-es-token.js
+        - clean
         command:
         - /usr/share/kibana/node/bin/node
-        args:
-        - /usr/share/kibana/helm-scripts/manage-es-token.js
-        - clean
         env:
         - name: ELASTICSEARCH_USERNAME
           valueFrom:
             secretKeyRef:
+              key: username
               name: elasticsearch-master-credentials
-              key: username
         - name: ELASTICSEARCH_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: password
               name: elasticsearch-master-credentials
-              key: password
         - name: ELASTICSEARCH_SSL_CERTIFICATEAUTHORITIES
           value: /usr/share/kibana/config/certs/ca.crt
+        image: docker.elastic.co/kibana/kibana@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65532
         volumeMounts:
-        - name: elasticsearch-certs
-          mountPath: /usr/share/kibana/config/certs
+        - mountPath: /usr/share/kibana/config/certs
+          name: elasticsearch-certs
           readOnly: true
-        - name: kibana-helm-scripts
-          mountPath: /usr/share/kibana/helm-scripts
-      serviceAccount: post-delete-my-kibana-kibana
+        - mountPath: /usr/share/kibana/helm-scripts
+          name: kibana-helm-scripts
+        - mountPath: /usr/share/kibana/config/secrets
+          name: elasticsearch-credentials
+          readOnly: true
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65532
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: post-delete-my-kibana-kibana
       volumes:
       - name: elasticsearch-certs
         secret:
           secretName: elasticsearch-master-certs
-      - name: kibana-helm-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-kibana-kibana-helm-scripts
-          defaultMode: 493
+        name: kibana-helm-scripts
+      - name: elasticsearch-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -7,10 +7,10 @@
   labels:
     app: kibana
+    app.kubernetes.io/instance: my-kibana
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kibana
+    app.kubernetes.io/version: 7.x.x
     heritage: Helm
     release: my-kibana
-    app.kubernetes.io/name: kibana
-    app.kubernetes.io/instance: my-kibana
-    app.kubernetes.io/version: 7.x.x
-    app.kubernetes.io/managed-by: Helm
   name: post-delete-my-kibana-kibana
   namespace: my-namespace
@@ -20,4 +20,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/clean-kibana-token: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
@@ -30,14 +31,4 @@
         - /usr/share/kibana/node/bin/node
         env:
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
         - name: ELASTICSEARCH_SSL_CERTIFICATEAUTHORITIES
           value: /usr/share/kibana/config/certs/ca.crt
@@ -69,4 +60,12 @@
           name: elasticsearch-credentials
           readOnly: true
+        - mountPath: /usr/share/kibana/config/secrets/username
+          name: elasticsearch-credentials
+          readOnly: true
+          subPath: username
+        - mountPath: /usr/share/kibana/config/secrets/password
+          name: elasticsearch-credentials
+          readOnly: true
+          subPath: password
       restartPolicy: Never
       securityContext:
@@ -80,8 +79,8 @@
         secret:
           secretName: elasticsearch-master-certs
-      - configMap:
+      - name: kibana-helm-scripts
+        configMap:
           defaultMode: 493
           name: my-kibana-kibana-helm-scripts
-        name: kibana-helm-scripts
       - name: elasticsearch-credentials
         secret:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
