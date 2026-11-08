# case_071 · DaemonSet `my-fluent-bit`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,52 +2,65 @@
 kind: DaemonSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-fluent-bit
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: fluent-bit
+    app.kubernetes.io/version: 3.1.7
+    helm.sh/chart: fluent-bit-0.47.9
   name: my-fluent-bit
-  namespace: default
-  labels:
-    helm.sh/chart: fluent-bit-0.47.9
-    app.kubernetes.io/name: fluent-bit
-    app.kubernetes.io/instance: my-fluent-bit
-    app.kubernetes.io/version: 3.1.7
-    app.kubernetes.io/managed-by: Helm
+  namespace: logging
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-fluent-bit
       app.kubernetes.io/name: fluent-bit
-      app.kubernetes.io/instance: my-fluent-bit
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: fluent-bit
-        app.kubernetes.io/instance: my-fluent-bit
       annotations:
         checksum/config: f849ae7c07b04553519b700b7e29762089b4eb3b0f535219272c954d4aceaf65
+      labels:
+        app.kubernetes.io/instance: my-fluent-bit
+        app.kubernetes.io/name: fluent-bit
     spec:
-      serviceAccountName: my-fluent-bit
-      hostNetwork: false
-      dnsPolicy: ClusterFirst
       containers:
-      - name: fluent-bit
-        image: cr.fluentbit.io/fluent/fluent-bit:3.1.7
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --workdir=/fluent-bit/etc
+        - --config=/fluent-bit/etc/conf/fluent-bit.conf
         command:
         - /fluent-bit/bin/fluent-bit
-        args:
-        - --workdir=/fluent-bit/etc
-        - --config=/fluent-bit/etc/conf/fluent-bit.conf
-        ports:
-        - name: http
-          containerPort: 2020
-          protocol: TCP
+        image: cr.fluentbit.io/fluent/fluent-bit@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: http
+        name: fluent-bit
+        ports:
+        - containerPort: 2020
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /api/v1/health
             port: http
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: config
-          mountPath: /fluent-bit/etc/conf
+        - mountPath: /fluent-bit/etc/conf
+          name: config
         - mountPath: /var/log
           name: varlog
@@ -58,8 +71,17 @@
           name: etcmachineid
           readOnly: true
+      dnsPolicy: ClusterFirst
+      hostNetwork: false
+      serviceAccountName: my-fluent-bit
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-fluent-bit
+        name: config
       - hostPath:
           path: /var/log
```
