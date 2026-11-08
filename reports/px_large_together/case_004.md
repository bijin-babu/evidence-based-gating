# case_004 · Job `post-delete-my-kibana-kibana`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 5 |
| kubescape | 26 | 12 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 18, kics 20, kubescape 26 | False |
| 1 | 20 | checkov 2, kics 6, kubescape 12 | True |
| 2 | 18 | checkov 1, kics 5, kubescape 12 | True |
| 3 | 18 | checkov 1, kics 5, kubescape 12 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,73 @@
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
+  name: post-delete-my-kibana-kibana
+  namespace: my-namespace
 spec:
   backoffLimit: 3
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+        image: docker.elastic.co/kibana/kibana@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: elasticsearch-certs
-          mountPath: /usr/share/kibana/config/certs
+        - mountPath: /usr/share/kibana/config/certs
+          name: elasticsearch-certs
           readOnly: true
-        - name: kibana-helm-scripts
-          mountPath: /usr/share/kibana/helm-scripts
+        - mountPath: /usr/share/kibana/helm-scripts
+          name: kibana-helm-scripts
+        - mountPath: /usr/share/kibana/config/secrets
+          name: elasticsearch-credentials
+          readOnly: true
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: post-delete-my-kibana-kibana
       volumes:
@@ -48,6 +76,9 @@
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,70 @@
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
+  name: post-delete-my-kibana-kibana
+  namespace: my-namespace
 spec:
   backoffLimit: 3
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
-      restartPolicy: Never
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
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
+        image: docker.elastic.co/kibana/kibana@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: elasticsearch-certs
-          mountPath: /usr/share/kibana/config/certs
+        - mountPath: /usr/share/kibana/config/certs
+          name: elasticsearch-certs
           readOnly: true
-        - name: kibana-helm-scripts
-          mountPath: /usr/share/kibana/helm-scripts
+        - mountPath: /usr/share/kibana/helm-scripts
+          name: kibana-helm-scripts
+      restartPolicy: Never
       serviceAccount: post-delete-my-kibana-kibana
       volumes:
@@ -48,6 +73,6 @@
         secret:
           secretName: elasticsearch-master-certs
-      - name: kibana-helm-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-kibana-kibana-helm-scripts
-          defaultMode: 493
+        name: kibana-helm-scripts
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -19,9 +19,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -60,5 +55,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /usr/share/kibana/config/certs
@@ -68,4 +63,9 @@
           name: kibana-helm-scripts
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: post-delete-my-kibana-kibana
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -62,4 +62,7 @@
         - mountPath: /usr/share/kibana/helm-scripts
           name: kibana-helm-scripts
+        - mountPath: /usr/share/kibana/config/secrets
+          name: elasticsearch-credentials
+          readOnly: true
       restartPolicy: Never
       securityContext:
@@ -77,2 +80,5 @@
           name: my-kibana-kibana-helm-scripts
         name: kibana-helm-scripts
+      - name: elasticsearch-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -26,14 +26,4 @@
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
```
</details>
