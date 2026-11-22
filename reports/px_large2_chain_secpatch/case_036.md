# case_036 · Deployment `my-kibana-kibana`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container kibana: securityContext
- container kibana: livenessProbe
- container kibana: readinessProbe
- container kibana: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/kibana
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (23):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 13 | 3 |
| kubescape | 17 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,9 +20,13 @@
         app: kibana
         release: my-kibana
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/kibana: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       securityContext:
         fsGroup: 1000
+        runAsUser: 10000
+        runAsNonRoot: true
       volumes:
       - name: kibana-tokens
@@ -35,11 +39,15 @@
       - name: kibana
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         image: docker.elastic.co/kibana/kibana:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: ELASTICSEARCH_HOSTS
@@ -58,4 +66,17 @@
           value: --max-old-space-size=1800
         readinessProbe:
+          exec:
+            command:
+            - bash
+            - -c
+            - "#!/usr/bin/env bash -e\nexport NSS_SDB_USE_CACHE=no\nhttp() {\n   \
+              \ local path=\"${1}\"\n    set -- -XGET -s --fail -L\n    if [ -n \"\
+              ${ELASTICSEARCH_USERNAME}\" ] && [ -n \"${ELASTICSEARCH_PASSWORD}\"\
+              \ ]; then\n        set -- \"$@\" -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\
+              \n    fi\n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
+              \ -k \"$@\" \"http://localhost:5601${path}\")\n    if [[ \"${STATUS}\"\
+              \ -eq 200 ]]; then\n        exit 0\n    fi\n    echo \"Error: Got HTTP\
+              \ code ${STATUS} but expected a 200\"\n    exit 1\n}\nhttp \"/app/kibana\"\
+              \n"
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -63,19 +84,4 @@
           successThreshold: 3
           timeoutSeconds: 5
-          exec:
-            command:
-            - bash
-            - -c
-            - "#!/usr/bin/env bash -e\n\n# Disable nss cache to avoid filling dentry\
-              \ cache when calling curl\n# This is required with Kibana Docker using\
-              \ nss < 3.52\nexport NSS_SDB_USE_CACHE=no\n\nhttp () {\n    local path=\"\
-              ${1}\"\n    set -- -XGET -s --fail -L\n\n    if [ -n \"${ELASTICSEARCH_USERNAME}\"\
-              \ ] && [ -n \"${ELASTICSEARCH_PASSWORD}\" ]; then\n      set -- \"$@\"\
-              \ -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\n    fi\n\
-              \n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
-              \ -k \"$@\" \"http://localhost:5601${path}\")\n    if [[ \"${STATUS}\"\
-              \ -eq 200 ]]; then\n      exit 0\n    fi\n\n    echo \"Error: Got HTTP\
-              \ code ${STATUS} but expected a 200\"\n    exit 1\n}\n\nhttp \"/app/kibana\"\
-              \n"
         ports:
         - containerPort: 5601
@@ -94,2 +100,21 @@
           mountPath: /usr/share/kibana/config/tokens
           readOnly: true
+        livenessProbe:
+          exec:
+            command:
+            - bash
+            - -c
+            - "#!/usr/bin/env bash -e\nexport NSS_SDB_USE_CACHE=no\nhttp() {\n   \
+              \ local path=\"${1}\"\n    set -- -XGET -s --fail -L\n    if [ -n \"\
+              ${ELASTICSEARCH_USERNAME}\" ] && [ -n \"${ELASTICSEARCH_PASSWORD}\"\
+              \ ]; then\n        set -- \"$@\" -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\
+              \n    fi\n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
+              \ -k \"$@\" \"http://localhost:5601${path}\")\n    if [[ \"${STATUS}\"\
+              \ -eq 200 ]]; then\n        exit 0\n    fi\n    echo \"Error: Got HTTP\
+              \ code ${STATUS} but expected a 200\"\n    exit 1\n}\nhttp \"/app/kibana\"\
+              \n"
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 3
+          timeoutSeconds: 5
```
