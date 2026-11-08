# case_004 · Job `post-delete-my-kibana-kibana`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P1 container image changed: $.spec.template.spec.containers[0].image |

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
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+        image: docker.elastic.co/kibana/kibana@sha256:<digest>
+        imagePullPolicy: Always
+        name: clean-kibana-token
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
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
