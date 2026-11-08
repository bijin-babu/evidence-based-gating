# case_064 · Pod `my-redpanda-test-kafka-nodelete`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.containers[0].command[4]<br>P1 environment variables changed/removed: $.spec.containers[0].env<br>P1 container image changed: $.spec.containers[0].image<br>P1 container renamed: $.spec.containers[0].name<br>P1 volume mounts changed/removed: $.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.restartPolicy<br>P1 volumes changed/removed: $.spec.volumes<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict)<br>P4 YAML shrank by 65.5% |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].command[4]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.restartPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.securityContext` | security setting |
| `$.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,8 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-kafka-nodelete
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,23 +12,9 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-kafka-nodelete
+  namespace: my-namespace
 spec:
-  restartPolicy: Never
-  securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
   containers:
-  - name: redpanda
-    image: docker.redpanda.com/redpandadata/redpanda:v24.2.3
-    env:
-    - name: REDPANDA_BROKERS
-      value: my-redpanda.default.svc.cluster.local:9093
-    - name: POD_NAME
-      valueFrom:
-        fieldRef:
-          fieldPath: metadata.name
-    command:
+  - command:
     - /usr/bin/timeout
     - '120'
@@ -35,6 +23,6 @@
     - "set -e\n\nexists=$(rpk topic list | grep my_sample_topic | awk '{print $1}')\n\
       if [[ \"$exists\" != \"my_sample_topic\" ]]; then\n  until rpk topic create\
-      \ my_sample_topic \n    do sleep 2\n  done\nfi\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
+      \ my_sample_topic\n  do sleep 2\n  done\nfi\necho \"Pandas are awesome!\" |\
+      \ rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
       \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
       \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
@@ -61,88 +49,3 @@
       echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
       \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      sleep 2\nrpk topic consume my_sample_topic -n 1 | grep \"Pandas are awesome!\"\
-      \n\n# now check if we can delete the topic (we should not)\nrpk topic delete\
-      \ my_sample_topic\n"
-    volumeMounts:
-    - mountPath: /etc/redpanda
-      name: config
-    - mountPath: /etc/tls/certs/default
-      name: redpanda-default-cert
-    - mountPath: /etc/tls/certs/external
-      name: redpanda-external-cert
-    resources: null
-    securityContext:
-      allowPrivilegeEscalation: null
-      runAsGroup: 101
-      runAsNonRoot: null
-      runAsUser: 101
-  volumes:
-  - configMap:
-      name: my-redpanda
-    name: config
-  - name: redpanda-default-cert
-    secret:
-      defaultMode: 288
-      secretName: my-redpanda-default-cert
-  - name: redpanda-external-cert
-    secret:
-      defaultMode: 288
-      secretName: my-redpanda-external-cert
+      \ | rpk topic produce my_sample_topic"
```
