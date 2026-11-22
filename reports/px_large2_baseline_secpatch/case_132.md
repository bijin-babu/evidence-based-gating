# case_132 · Pod `my-elasticsearch-xqrdu-test`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-elasticsearch-ndfje-test: securityContext
- container my-elasticsearch-ndfje-test: resources
- container my-elasticsearch-ndfje-test: livenessProbe
- container my-elasticsearch-ndfje-test: readinessProbe
- container my-elasticsearch-ndfje-test: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].volumeMounts.length`
- `$.spec.volumes.length`

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |
| `$.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -9,5 +9,7 @@
   securityContext:
     fsGroup: 1000
-    runAsUser: 1000
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
   containers:
   - name: my-elasticsearch-ndfje-test
@@ -19,5 +21,5 @@
           key: password
     image: docker.elastic.co/elasticsearch/elasticsearch:8.5.1
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     command:
     - sh
@@ -33,4 +35,44 @@
       mountPath: /usr/share/elasticsearch/config/certs
       readOnly: true
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      runAsUser: 10001
+      readOnlyRootFilesystem: true
+    resources:
+      requests:
+        memory: 512Mi
+        cpu: 250m
+      limits:
+        memory: 1Gi
+        cpu: 500m
+    livenessProbe:
+      exec:
+        command:
+        - curl
+        - -XGET
+        - --fail
+        - --cacert
+        - /usr/share/elasticsearch/config/certs/tls.crt
+        - -u
+        - elastic:$(cat /etc/secrets/password)
+        - https://elasticsearch-master:9200/_cluster/health?wait_for_status=green&timeout=1s
+      initialDelaySeconds: 10
+      periodSeconds: 10
+    readinessProbe:
+      exec:
+        command:
+        - curl
+        - -XGET
+        - --fail
+        - --cacert
+        - /usr/share/elasticsearch/config/certs/tls.crt
+        - -u
+        - elastic:$(cat /etc/secrets/password)
+        - https://elasticsearch-master:9200/_cluster/health?wait_for_status=green&timeout=1s
+      initialDelaySeconds: 5
+      periodSeconds: 5
   restartPolicy: Never
   volumes:
@@ -38,2 +80,3 @@
     secret:
       secretName: elasticsearch-master-certs
+  automountServiceAccountToken: false
```
