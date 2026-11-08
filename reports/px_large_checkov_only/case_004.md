# case_004 · Job `post-delete-my-kibana-kibana`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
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
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,60 @@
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
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: post-delete-my-kibana-kibana
       volumes:
@@ -48,6 +63,6 @@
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,60 @@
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        image: docker.elastic.co/kibana/kibana@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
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
@@ -50,4 +65,4 @@
       - name: kibana-helm-scripts
         configMap:
+          defaultMode: 493
           name: my-kibana-kibana-helm-scripts
-          defaultMode: 493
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
@@ -33,12 +28,4 @@
         - name: ELASTICSEARCH_SSL_CERTIFICATEAUTHORITIES
           value: /usr/share/kibana/config/certs/ca.crt
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
         image: docker.elastic.co/kibana/kibana@sha256:<image-digest>
         imagePullPolicy: Always
@@ -51,4 +38,12 @@
             cpu: 250m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /usr/share/kibana/config/certs
@@ -58,4 +53,9 @@
           name: kibana-helm-scripts
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: post-delete-my-kibana-kibana
       volumes:
@@ -63,6 +63,6 @@
         secret:
           secretName: elasticsearch-master-certs
-      - name: kibana-helm-scripts
-        configMap:
+      - configMap:
           defaultMode: 493
           name: my-kibana-kibana-helm-scripts
+        name: kibana-helm-scripts
```
</details>
