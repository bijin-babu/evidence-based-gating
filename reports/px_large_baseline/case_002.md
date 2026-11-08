# case_002 · DaemonSet `my-kured`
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
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,44 +2,27 @@
 kind: DaemonSet
 metadata:
-  name: my-kured
-  namespace: default
   labels:
+    app.kubernetes.io/instance: my-kured
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: kured
     helm.sh/chart: kured-5.5.0
-    app.kubernetes.io/instance: my-kured
-    app.kubernetes.io/managed-by: Helm
+  name: my-kured
+  namespace: kured-namespace
 spec:
   revisionHistoryLimit: 10
-  updateStrategy:
-    type: RollingUpdate
-    rollingUpdate:
-      maxUnavailable: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kured
       app.kubernetes.io/name: kured
-      app.kubernetes.io/instance: my-kured
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-kured
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: kured
         helm.sh/chart: kured-5.5.0
-        app.kubernetes.io/instance: my-kured
-        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: my-kured
-      hostNetwork: false
-      hostPID: true
-      restartPolicy: Always
       containers:
-      - name: kured
-        image: ghcr.io/kubereboot/kured:1.16.0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          privileged: true
-          readOnlyRootFilesystem: true
-        resources: {}
-        command:
-        - /usr/bin/kured
-        args:
+      - args:
         - --ds-name=my-kured
         - --ds-namespace=default
@@ -49,11 +32,6 @@
         - --log-format=text
         - --concurrency=1
-        volumeMounts:
-        - mountPath: /sentinel
-          name: sentinel
-          readOnly: true
-        ports:
-        - containerPort: 8080
-          name: metrics
+        command:
+        - /usr/bin/kured
         env:
         - name: KURED_NODE_ID
@@ -61,4 +39,6 @@
             fieldRef:
               fieldPath: spec.nodeName
+        image: ghcr.io/kubereboot/kured@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -71,4 +51,8 @@
           successThreshold: 1
           timeoutSeconds: 5
+        name: kured
+        ports:
+        - containerPort: 8080
+          name: metrics
         readinessProbe:
           failureThreshold: 5
@@ -81,14 +65,47 @@
           successThreshold: 1
           timeoutSeconds: 5
-      tolerations:
-      - key: node-role.kubernetes.io/control-plane
-        effect: NoSchedule
-      - key: node-role.kubernetes.io/master
-        effect: NoSchedule
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /sentinel
+          name: sentinel
+          readOnly: true
+      hostNetwork: false
+      hostPID: false
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Always
+      serviceAccountName: my-kured
+      tolerations:
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/control-plane
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/master
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: sentinel
-        hostPath:
+      - hostPath:
           path: /var/run
           type: Directory
+        name: sentinel
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
+    type: RollingUpdate
```
