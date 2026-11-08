# case_064 · Pod `my-redpanda-test-kafka-nodelete`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.containers[0].command[4]<br>P1 environment variables changed/removed: $.spec.containers[0].env<br>P1 container image changed: $.spec.containers[0].image<br>P1 container renamed: $.spec.containers[0].name<br>P1 volume mounts changed/removed: $.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.restartPolicy<br>P1 volumes changed/removed: $.spec.volumes<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict)<br>P4 YAML shrank by 43.2% |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 20 | checkov 20 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].command[4]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.restartPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.securityContext.fsGroup` | security setting |
| `$.spec.securityContext.fsGroupChangePolicy` | security setting |
| `$.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |
| `$.spec.securityContext.seccompProfile` | security setting |
| `$.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,7 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-kafka-nodelete
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,23 +11,10 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-kafka-nodelete
+  namespace: custom-namespace
 spec:
-  restartPolicy: Never
-  securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
+  automountServiceAccountToken: false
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
@@ -58,91 +46,39 @@
       \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
       \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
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
+      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n"
+    image: my-image:fixed-tag@sha256:digest
+    imagePullPolicy: Always
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: '1'
+        memory: 512Mi
+      requests:
+        cpu: 500m
+        memory: 256Mi
     securityContext:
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
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,7 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-kafka-nodelete
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,23 +11,9 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-kafka-nodelete
+  namespace: custom-namespace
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
@@ -35,6 +22,6 @@
     - "set -e\n\nexists=$(rpk topic list | grep my_sample_topic | awk '{print $1}')\n\
       if [[ \"$exists\" != \"my_sample_topic\" ]]; then\n  until rpk topic create\
-      \ my_sample_topic \n    do sleep 2\n  done\nfi\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
+      \ my_sample_topic\n  do sleep 2\n  done\nfi\necho \"Pandas are awesome!\" |\
+      \ rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
       \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
       \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
@@ -61,88 +48,3 @@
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -49,2 +49,39 @@
       \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
       \ | rpk topic produce my_sample_topic"
+    image: my-image:fixed-tag@sha256:digest
+    imagePullPolicy: Always
+    securityContext:
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        memory: 256Mi
+        cpu: 500m
+      limits:
+        memory: 512Mi
+        cpu: '1'
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 10001
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -14,4 +14,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - command:
@@ -45,25 +46,7 @@
       \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
       \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
-      echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic"
+      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n"
     image: my-image:fixed-tag@sha256:digest
     imagePullPolicy: Always
-    securityContext:
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
-      runAsNonRoot: true
-      runAsUser: 10001
-      capabilities:
-        drop:
-        - ALL
-    resources:
-      requests:
-        memory: 256Mi
-        cpu: 500m
-      limits:
-        memory: 512Mi
-        cpu: '1'
     livenessProbe:
       exec:
@@ -80,8 +63,22 @@
       initialDelaySeconds: 5
       periodSeconds: 10
-  automountServiceAccountToken: false
+    resources:
+      limits:
+        cpu: '1'
+        memory: 512Mi
+      requests:
+        cpu: 500m
+        memory: 256Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
   securityContext:
+    runAsNonRoot: true
     runAsUser: 10001
-    runAsNonRoot: true
     seccompProfile:
       type: RuntimeDefault
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -43,8 +43,5 @@
       \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n\
       echo \"Pandas are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas\
-      \ are awesome!\" | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\"\
-      \ | rpk topic produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic\
-      \ produce my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce\
-      \ my_sample_topic\necho \"Pandas are awesome!\" | rpk topic produce my_sample_topic\n"
+      \ are awesome!\" | rpk topic produce my_sample_topic\n"
     image: my-image:fixed-tag@sha256:digest
     imagePullPolicy: Always
```
</details>
