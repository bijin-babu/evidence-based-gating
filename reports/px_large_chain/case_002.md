# case_002 · DaemonSet `my-kured`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].hostPath.path, $.spec.template.spec.volumes[0].hostPath.type<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 22 | 6 |
| kubescape | 24 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 16, kics 22, kubescape 24 | False |
| 1 | 18 | checkov 2, kics 7, kubescape 9 | True |
| 2 | 16 | checkov 1, kics 6, kubescape 9 | True |
| 3 | 16 | checkov 1, kics 6, kubescape 9 | False |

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
| `$.spec.template.spec.volumes[0].hostPath.path` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[0].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,44 +2,28 @@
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
+      automountServiceAccountToken: false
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
@@ -49,11 +33,6 @@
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
@@ -61,4 +40,6 @@
             fieldRef:
               fieldPath: spec.nodeName
+        image: ghcr.io/kubereboot/kured@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -71,4 +52,8 @@
           successThreshold: 1
           timeoutSeconds: 5
+        name: kured
+        ports:
+        - containerPort: 8080
+          name: metrics
         readinessProbe:
           failureThreshold: 5
@@ -81,14 +66,49 @@
           successThreshold: 1
           timeoutSeconds: 5
-      tolerations:
-      - key: node-role.kubernetes.io/control-plane
-        effect: NoSchedule
-      - key: node-role.kubernetes.io/master
-        effect: NoSchedule
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /sentinel
+          name: sentinel
+          readOnly: true
+      hostNetwork: false
+      hostPID: false
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-kured
+      tolerations:
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/control-plane
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/master
       volumes:
-      - name: sentinel
-        hostPath:
-          path: /var/run
-          type: Directory
+      - hostPath:
+          path: /var/run/kured/sentinel
+          type: DirectoryOrCreate
+        name: sentinel
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,44 +2,28 @@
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
+      automountServiceAccountToken: false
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
@@ -49,11 +33,6 @@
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
@@ -61,4 +40,6 @@
             fieldRef:
               fieldPath: spec.nodeName
+        image: ghcr.io/kubereboot/kured@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -71,4 +52,8 @@
           successThreshold: 1
           timeoutSeconds: 5
+        name: kured
+        ports:
+        - containerPort: 8080
+          name: metrics
         readinessProbe:
           failureThreshold: 5
@@ -81,14 +66,47 @@
           successThreshold: 1
           timeoutSeconds: 5
-      tolerations:
-      - key: node-role.kubernetes.io/control-plane
-        effect: NoSchedule
-      - key: node-role.kubernetes.io/master
-        effect: NoSchedule
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /sentinel
+          name: sentinel
+          readOnly: true
+      hostNetwork: false
+      hostPID: false
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-kured
+      tolerations:
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/control-plane
+      - effect: NoSchedule
+        key: node-role.kubernetes.io/master
       volumes:
-      - name: sentinel
-        hostPath:
-          path: /var/run
-          type: Directory
+      - hostPath:
+          path: /var/run/kured
+          type: DirectoryOrCreate
+        name: sentinel
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -81,5 +81,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /sentinel
@@ -93,5 +93,7 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
@@ -104,5 +106,5 @@
       volumes:
       - hostPath:
-          path: /var/run/kured
+          path: /var/run/kured/sentinel
           type: DirectoryOrCreate
         name: sentinel
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>
