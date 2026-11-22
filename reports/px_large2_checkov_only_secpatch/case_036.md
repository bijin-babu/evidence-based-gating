# case_036 · Deployment `my-kibana-kibana`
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
- container kibana: securityContext
- container kibana: livenessProbe
- container kibana: readinessProbe
- container kibana: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.initContainers`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |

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
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,9 +20,11 @@
         app: kibana
         release: my-kibana
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       securityContext:
         fsGroup: 1000
+        runAsUser: 10000
       volumes:
       - name: kibana-tokens
@@ -35,11 +37,13 @@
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
         image: docker.elastic.co/kibana/kibana:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: ELASTICSEARCH_HOSTS
@@ -58,9 +62,4 @@
           value: --max-old-space-size=1800
         readinessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 3
-          timeoutSeconds: 5
           exec:
             command:
@@ -71,11 +70,16 @@
               \ nss < 3.52\nexport NSS_SDB_USE_CACHE=no\n\nhttp () {\n    local path=\"\
               ${1}\"\n    set -- -XGET -s --fail -L\n\n    if [ -n \"${ELASTICSEARCH_USERNAME}\"\
-              \ ] && [ -n \"${ELASTICSEARCH_PASSWORD}\" ]; then\n      set -- \"$@\"\
-              \ -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\n    fi\n\
-              \n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
+              \ ] && [ -n \"${ELASTICSEARCH_PASSWORD}\" ]; then\n        set -- \"\
+              $@\" -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\n  \
+              \  fi\n\n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
               \ -k \"$@\" \"http://localhost:5601${path}\")\n    if [[ \"${STATUS}\"\
-              \ -eq 200 ]]; then\n      exit 0\n    fi\n\n    echo \"Error: Got HTTP\
-              \ code ${STATUS} but expected a 200\"\n    exit 1\n}\n\nhttp \"/app/kibana\"\
-              \n"
+              \ -eq 200 ]]; then\n        exit 0\n    fi\n\n    echo \"Error: Got\
+              \ HTTP code ${STATUS} but expected a 200\"\n    exit 1\n}\n\nhttp \"\
+              /app/kibana\"\n"
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 3
+          timeoutSeconds: 5
         ports:
         - containerPort: 5601
@@ -94,2 +98,23 @@
           mountPath: /usr/share/kibana/config/tokens
           readOnly: true
+        livenessProbe:
+          exec:
+            command:
+            - bash
+            - -c
+            - "#!/usr/bin/env bash -e\n\n# Disable nss cache to avoid filling dentry\
+              \ cache when calling curl\n# This is required with Kibana Docker using\
+              \ nss < 3.52\nexport NSS_SDB_USE_CACHE=no\n\nhttp () {\n    local path=\"\
+              ${1}\"\n    set -- -XGET -s --fail -L\n\n    if [ -n \"${ELASTICSEARCH_USERNAME}\"\
+              \ ] && [ -n \"${ELASTICSEARCH_PASSWORD}\" ]; then\n        set -- \"\
+              $@\" -u \"${ELASTICSEARCH_USERNAME}:${ELASTICSEARCH_PASSWORD}\"\n  \
+              \  fi\n\n    STATUS=$(curl --output /dev/null --write-out \"%{http_code}\"\
+              \ -k \"$@\" \"http://localhost:5601${path}\")\n    if [[ \"${STATUS}\"\
+              \ -eq 200 ]]; then\n        exit 0\n    fi\n\n    echo \"Error: Got\
+              \ HTTP code ${STATUS} but expected a 200\"\n    exit 1\n}\n\nhttp \"\
+              /app/kibana\"\n"
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 3
+          timeoutSeconds: 5
```
