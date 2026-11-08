# case_049 · Deployment `my-edge-stack`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].args[0]<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].args[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,55 +2,93 @@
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -68,57 +106,36 @@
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
         securityContext:
-          allowPrivilegeEscalation: false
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
+          capabilities:
+            drop:
+            - ALL
+          runAsUser: 8888
         resources:
           limits:
-            cpu: 1000m
-            memory: 600Mi
+            cpu: 100m
+            memory: 100Mi
           requests:
-            cpu: 200m
-            memory: 300Mi
-      imagePullSecrets: []
-      dnsPolicy: ClusterFirst
-      hostNetwork: false
+            cpu: 50m
+            memory: 50Mi
+      securityContext:
+        runAsUser: 8888
+      serviceAccountName: my-edge-stack
+      automountServiceAccountToken: false
+      volumes:
+      - downwardAPI:
+          items:
+          - fieldRef:
+              fieldPath: metadata.labels
+            path: labels
+        name: ambassador-pod-info
```
