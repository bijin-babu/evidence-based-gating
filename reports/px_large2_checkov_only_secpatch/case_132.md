# case_132 · Pod `my-elasticsearch-xqrdu-test`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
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
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].env[0].value`
- `$.spec.containers[0].env[0].valueFrom`
- `$.spec.containers[0].volumeMounts.length`
- `$.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -6,8 +6,11 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
 spec:
   securityContext:
     fsGroup: 1000
     runAsUser: 1000
+    seccompProfile:
+      type: RuntimeDefault
   containers:
   - name: my-elasticsearch-ndfje-test
@@ -19,5 +22,5 @@
           key: password
     image: docker.elastic.co/elasticsearch/elasticsearch:8.5.1
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     command:
     - sh
@@ -33,4 +36,44 @@
       mountPath: /usr/share/elasticsearch/config/certs
       readOnly: true
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsUser: 10000
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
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
+      initialDelaySeconds: 10
+      periodSeconds: 10
   restartPolicy: Never
   volumes:
@@ -38,2 +81,3 @@
     secret:
       secretName: elasticsearch-master-certs
+  automountServiceAccountToken: false
```
