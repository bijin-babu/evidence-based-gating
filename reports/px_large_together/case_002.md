# case_002 · DaemonSet `my-kured`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.template.spec.containers[0].args[1]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].hostPath.path, $.spec.template.spec.volumes[0].hostPath.type<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
| 3 | 16 | checkov 1, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,46 +2,30 @@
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
+  namespace: kured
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
-        - --ds-namespace=default
+        - --ds-namespace=kured
         - --metrics-port=8080
         - --reboot-sentinel=/sentinel/reboot-required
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
@@ -81,14 +66,46 @@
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
+          runAsUser: 10000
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
+        runAsUser: 10000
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
+          path: /var/run/sentinel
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
@@ -2,46 +2,29 @@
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
+  namespace: kured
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
-        - --ds-namespace=default
+        - --ds-namespace=kured
         - --metrics-port=8080
         - --reboot-sentinel=/sentinel/reboot-required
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
+        image: ghcr.io/kubereboot/kured@sha256:<IMAGE_DIGEST>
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -23,4 +23,5 @@
         helm.sh/chart: kured-5.5.0
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -80,5 +81,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /sentinel
@@ -90,4 +91,8 @@
         kubernetes.io/os: linux
       restartPolicy: Always
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-kured
       tolerations:
@@ -96,12 +101,7 @@
       - effect: NoSchedule
         key: node-role.kubernetes.io/master
-      automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       volumes:
       - hostPath:
-          path: /var/run
+          path: /var/run/sentinel
           type: Directory
         name: sentinel
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -104,5 +104,5 @@
       - hostPath:
           path: /var/run/sentinel
-          type: Directory
+          type: DirectoryOrCreate
         name: sentinel
   updateStrategy:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>
