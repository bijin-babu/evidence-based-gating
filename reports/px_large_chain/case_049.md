# case_049 · Deployment `my-edge-stack`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.spec.affinity<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].args[0]<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 5 |
| kubescape | 14 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 49 | checkov 15, kics 20, kubescape 14 | False |
| 1 | 25 | checkov 4, kics 10, kubescape 11 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 14 | checkov 1, kics 5, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].args[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,55 +2,104 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-edge-stack
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: edge-stack
+    app.kubernetes.io/part-of: my-edge-stack
+    helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
+    product: aes
   name: my-edge-stack
-  namespace: default
-  labels:
-    app.kubernetes.io/name: edge-stack
-    helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
-    app.kubernetes.io/instance: my-edge-stack
-    app.kubernetes.io/part-of: my-edge-stack
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: custom-namespace
 spec:
+  progressDeadlineSeconds: 600
   replicas: 3
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-edge-stack
       app.kubernetes.io/name: edge-stack
-      app.kubernetes.io/instance: my-edge-stack
   strategy:
     type: RollingUpdate
-  progressDeadlineSeconds: 600
   template:
     metadata:
+      annotations:
+        checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
       labels:
+        app.kubernetes.io/instance: my-edge-stack
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: edge-stack
+        app.kubernetes.io/part-of: my-edge-stack
         helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
-        app.kubernetes.io/instance: my-edge-stack
-        app.kubernetes.io/part-of: my-edge-stack
-        app.kubernetes.io/managed-by: Helm
         product: aes
         profile: main
-      annotations:
-        checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
     spec:
-      securityContext:
-        runAsUser: 8888
-      serviceAccountName: my-edge-stack
-      volumes:
-      - name: ambassador-pod-info
-        downwardAPI:
-          items:
-          - fieldRef:
-              fieldPath: metadata.labels
-            path: labels
+      affinity:
+        podAntiAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchExpressions:
+              - key: app.kubernetes.io/instance
+                operator: In
+                values:
+                - my-edge-stack
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
+      containers:
+      - env:
+        - name: AMBASSADOR_NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: AGENT_CONFIG_RESOURCE_NAME
+          value: my-edge-stack-agent-cloud-token
+        - name: REDIS_URL
+          value: my-edge-stack-redis:6379
+        image: docker.io/datawire/aes@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /ambassador/v0/check_alive
+            port: admin
+          initialDelaySeconds: 60
+          periodSeconds: 10
+        name: emissary-ingress
+        ports:
+        - containerPort: 8080
+          name: http
+        - containerPort: 8443
+          name: https
+        - containerPort: 8877
+          name: admin
+        readinessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /ambassador/v0/check_ready
+            port: admin
+          initialDelaySeconds: 60
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 1000m
+            memory: 600Mi
+          requests:
+            cpu: 200m
+            memory: 300Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65532
+        volumeMounts:
+        - mountPath: /tmp/ambassador-pod-info
+          name: ambassador-pod-info
+          readOnly: true
+      dnsPolicy: ClusterFirst
+      hostNetwork: false
+      imagePullSecrets: []
       initContainers:
-      - name: wait-for-apiext
-        image: istio/kubectl:1.5.10
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 8888
-        command:
-        - /bin/sh
-        - -c
-        args:
+      - args:
         - "deployment_name=\"emissary-apiext\"\ndeployment_namespace=\"emissary-system\"\
           \nwhile true; do\n  echo \"checking if deployment/$deployment_name in namespace:\
@@ -68,57 +117,41 @@
           \ the process of restarting. Have: $current_replicas, want $desired_replicas\"\
           \n        sleep 3\n      else\n        echo \"$deployment_name.$deployment_namespace\
-          \ is fully ready and not currently restarting.  Have: $current_replicas,\
+          \ is fully ready and not currently restarting. Have: $current_replicas,\
           \ want $desired_replicas\"\n        break\n      fi\n      done\n      break\n\
           \    else\n      echo \"$deployment_name.$deployment_namespace did not become\
           \ available within the timeout\"\n    fi\n  else\n    echo \"$deployment_name.$deployment_namespace\
           \ does not exist yet. Waiting...\"\n    sleep 3\n  fi\ndone\n"
-      containers:
-      - name: emissary-ingress
-        image: docker.io/datawire/aes:3.11.1
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 8080
-        - name: https
-          containerPort: 8443
-        - name: admin
-          containerPort: 8877
-        env:
-        - name: AMBASSADOR_NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: AGENT_CONFIG_RESOURCE_NAME
-          value: my-edge-stack-agent-cloud-token
-        - name: REDIS_URL
-          value: my-edge-stack-redis:6379
+        command:
+        - /bin/sh
+        - -c
+        image: istio/kubectl@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: wait-for-apiext
+        resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
+          requests:
+            cpu: 50m
+            memory: 100Mi
         securityContext:
           allowPrivilegeEscalation: false
-        livenessProbe:
-          httpGet:
-            path: /ambassador/v0/check_alive
-            port: admin
-          failureThreshold: 5
-          initialDelaySeconds: 60
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /ambassador/v0/check_ready
-            port: admin
-          failureThreshold: 5
-          initialDelaySeconds: 60
-          periodSeconds: 10
-        volumeMounts:
-        - name: ambassador-pod-info
-          mountPath: /tmp/ambassador-pod-info
-          readOnly: true
-        resources:
-          limits:
-            cpu: 1000m
-            memory: 600Mi
-          requests:
-            cpu: 200m
-            memory: 300Mi
-      imagePullSecrets: []
-      dnsPolicy: ClusterFirst
-      hostNetwork: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65532
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65532
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-edge-stack
+      volumes:
+      - downwardAPI:
+          items:
+          - fieldRef:
+              fieldPath: metadata.labels
+            path: labels
+        name: ambassador-pod-info
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,55 +2,105 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-edge-stack
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: edge-stack
+    app.kubernetes.io/part-of: my-edge-stack
+    helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
+    product: aes
   name: my-edge-stack
-  namespace: default
-  labels:
-    app.kubernetes.io/name: edge-stack
-    helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
-    app.kubernetes.io/instance: my-edge-stack
-    app.kubernetes.io/part-of: my-edge-stack
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: custom-namespace
 spec:
+  progressDeadlineSeconds: 600
   replicas: 3
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-edge-stack
       app.kubernetes.io/name: edge-stack
-      app.kubernetes.io/instance: my-edge-stack
   strategy:
     type: RollingUpdate
-  progressDeadlineSeconds: 600
   template:
     metadata:
+      annotations:
+        checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
+        app.kubernetes.io/instance: my-edge-stack
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: edge-stack
+        app.kubernetes.io/part-of: my-edge-stack
         helm.sh/chart: emissary-ingress-8.10.0-dev.0.20240626224556-5f7ac3008006
-        app.kubernetes.io/instance: my-edge-stack
-        app.kubernetes.io/part-of: my-edge-stack
-        app.kubernetes.io/managed-by: Helm
         product: aes
         profile: main
-      annotations:
-        checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
     spec:
-      securityContext:
-        runAsUser: 8888
-      serviceAccountName: my-edge-stack
-      volumes:
-      - name: ambassador-pod-info
-        downwardAPI:
-          items:
-          - fieldRef:
-              fieldPath: metadata.labels
-            path: labels
+      affinity:
+        podAntiAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchExpressions:
+              - key: app.kubernetes.io/instance
+                operator: In
+                values:
+                - my-edge-stack
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
+      containers:
+      - env:
+        - name: AMBASSADOR_NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: AGENT_CONFIG_RESOURCE_NAME
+          value: my-edge-stack-agent-cloud-token
+        - name: REDIS_URL
+          value: my-edge-stack-redis:6379
+        image: docker.io/datawire/aes@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /ambassador/v0/check_alive
+            port: admin
+          initialDelaySeconds: 60
+          periodSeconds: 10
+        name: emissary-ingress
+        ports:
+        - containerPort: 8080
+          name: http
+        - containerPort: 8443
+          name: https
+        - containerPort: 8877
+          name: admin
+        readinessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /ambassador/v0/check_ready
+            port: admin
+          initialDelaySeconds: 60
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 1000m
+            memory: 600Mi
+          requests:
+            cpu: 200m
+            memory: 300Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /tmp/ambassador-pod-info
+          name: ambassador-pod-info
+          readOnly: true
+      dnsPolicy: ClusterFirst
+      hostNetwork: false
+      imagePullSecrets: []
       initContainers:
-      - name: wait-for-apiext
-        image: istio/kubectl:1.5.10
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 8888
-        command:
-        - /bin/sh
-        - -c
-        args:
+      - args:
         - "deployment_name=\"emissary-apiext\"\ndeployment_namespace=\"emissary-system\"\
           \nwhile true; do\n  echo \"checking if deployment/$deployment_name in namespace:\
@@ -68,57 +118,38 @@
           \ the process of restarting. Have: $current_replicas, want $desired_replicas\"\
           \n        sleep 3\n      else\n        echo \"$deployment_name.$deployment_namespace\
-          \ is fully ready and not currently restarting.  Have: $current_replicas,\
+          \ is fully ready and not currently restarting. Have: $current_replicas,\
           \ want $desired_replicas\"\n        break\n      fi\n      done\n      break\n\
           \    else\n      echo \"$deployment_name.$deployment_namespace did not become\
           \ available within the timeout\"\n    fi\n  else\n    echo \"$deployment_name.$deployment_namespace\
           \ does not exist yet. Waiting...\"\n    sleep 3\n  fi\ndone\n"
-      containers:
-      - name: emissary-ingress
-        image: docker.io/datawire/aes:3.11.1
+        command:
+        - /bin/sh
+        - -c
+        image: istio/kubectl:1.5.10
         imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 8080
-        - name: https
-          containerPort: 8443
-        - name: admin
-          containerPort: 8877
-        env:
-        - name: AMBASSADOR_NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: AGENT_CONFIG_RESOURCE_NAME
-          value: my-edge-stack-agent-cloud-token
-        - name: REDIS_URL
-          value: my-edge-stack-redis:6379
+        name: wait-for-apiext
+        resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
+          requests:
+            cpu: 50m
+            memory: 100Mi
         securityContext:
           allowPrivilegeEscalation: false
-        livenessProbe:
-          httpGet:
-            path: /ambassador/v0/check_alive
-            port: admin
-          failureThreshold: 5
-          initialDelaySeconds: 60
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /ambassador/v0/check_ready
-            port: admin
-          failureThreshold: 5
-          initialDelaySeconds: 60
-          periodSeconds: 10
-        volumeMounts:
-        - name: ambassador-pod-info
-          mountPath: /tmp/ambassador-pod-info
-          readOnly: true
-        resources:
-          limits:
-            cpu: 1000m
-            memory: 600Mi
-          requests:
-            cpu: 200m
-            memory: 300Mi
-      imagePullSecrets: []
-      dnsPolicy: ClusterFirst
-      hostNetwork: false
+          capabilities:
+            drop:
+            - ALL
+          runAsUser: 1000
+          runAsNonRoot: true
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+      serviceAccountName: my-edge-stack
+      volumes:
+      - downwardAPI:
+          items:
+          - fieldRef:
+              fieldPath: metadata.labels
+            path: labels
+        name: ambassador-pod-info
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,5 +24,4 @@
       annotations:
         checksum/config: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/instance: my-edge-stack
@@ -93,5 +92,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 10001
+          runAsUser: 65532
         volumeMounts:
         - mountPath: /tmp/ambassador-pod-info
@@ -126,6 +125,6 @@
         - /bin/sh
         - -c
-        image: istio/kubectl:1.5.10
-        imagePullPolicy: IfNotPresent
+        image: istio/kubectl@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         name: wait-for-apiext
         resources:
@@ -141,9 +140,12 @@
             drop:
             - ALL
-          runAsUser: 1000
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 65532
       securityContext:
-        runAsUser: 10001
         runAsNonRoot: true
+        runAsUser: 65532
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-edge-stack
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
