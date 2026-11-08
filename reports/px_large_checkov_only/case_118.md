# case_118 · Deployment `chaos-controller-manager`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,38 @@
 kind: Deployment
 metadata:
-  namespace: default
-  name: chaos-controller-manager
   labels:
-    helm.sh/chart: chaos-mesh-2.6.4
-    app.kubernetes.io/name: chaos-mesh
+    app.kubernetes.io/component: controller-manager
     app.kubernetes.io/instance: my-chaos-mesh
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: chaos-mesh
     app.kubernetes.io/part-of: chaos-mesh
     app.kubernetes.io/version: 2.6.4
-    app.kubernetes.io/component: controller-manager
+    helm.sh/chart: chaos-mesh-2.6.4
+  name: chaos-controller-manager
+  namespace: chaos-mesh
 spec:
   replicas: 3
   selector:
     matchLabels:
+      app.kubernetes.io/component: controller-manager
+      app.kubernetes.io/instance: my-chaos-mesh
       app.kubernetes.io/name: chaos-mesh
-      app.kubernetes.io/instance: my-chaos-mesh
-      app.kubernetes.io/component: controller-manager
   template:
     metadata:
+      annotations:
+        rollme: Kwj9I
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        helm.sh/chart: chaos-mesh-2.6.4
-        app.kubernetes.io/name: chaos-mesh
+        app.kubernetes.io/component: controller-manager
         app.kubernetes.io/instance: my-chaos-mesh
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: chaos-mesh
         app.kubernetes.io/part-of: chaos-mesh
         app.kubernetes.io/version: 2.6.4
-        app.kubernetes.io/component: controller-manager
-      annotations:
-        rollme: Kwj9I
+        helm.sh/chart: chaos-mesh-2.6.4
     spec:
-      securityContext: {}
-      serviceAccountName: chaos-controller-manager
+      automountServiceAccountToken: false
       containers:
-      - name: chaos-mesh
-        image: ghcr.io/chaos-mesh/chaos-mesh:v2.6.4
-        imagePullPolicy: IfNotPresent
-        resources:
-          limits: {}
-          requests:
-            cpu: 25m
-            memory: 256Mi
-        command:
+      - command:
         - /usr/local/bin/chaos-controller-manager
         env:
@@ -118,23 +110,57 @@
         - name: LEADER_ELECT_RETRY_PERIOD
           value: 2s
+        image: ghcr.io/chaos-mesh/chaos-mesh@sha256:<DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 10080
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        name: chaos-mesh
+        ports:
+        - containerPort: 10250
+          name: webhook
+        - containerPort: 10080
+          name: http
+        - containerPort: 10081
+          name: pprof
+        - containerPort: 10082
+          name: ctrl
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 10080
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 25m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: webhook-certs
-          mountPath: /etc/webhook/certs
+        - mountPath: /etc/webhook/certs
+          name: webhook-certs
           readOnly: true
-        - name: chaos-daemon-client-cert
-          mountPath: /etc/chaos-daemon/cert
+        - mountPath: /etc/chaos-daemon/cert
+          name: chaos-daemon-client-cert
           readOnly: true
-        - name: chaosd-client-cert
-          mountPath: /etc/chaosd/cert
+        - mountPath: /etc/chaosd/cert
+          name: chaosd-client-cert
           readOnly: true
-        ports:
-        - name: webhook
-          containerPort: 10250
-        - name: http
-          containerPort: 10080
-        - name: pprof
-          containerPort: 10081
-        - name: ctrl
-          containerPort: 10082
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+      serviceAccountName: chaos-controller-manager
       volumes:
       - name: webhook-certs
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,46 +2,37 @@
 kind: Deployment
 metadata:
-  namespace: default
-  name: chaos-controller-manager
   labels:
-    helm.sh/chart: chaos-mesh-2.6.4
-    app.kubernetes.io/name: chaos-mesh
+    app.kubernetes.io/component: controller-manager
     app.kubernetes.io/instance: my-chaos-mesh
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: chaos-mesh
     app.kubernetes.io/part-of: chaos-mesh
     app.kubernetes.io/version: 2.6.4
-    app.kubernetes.io/component: controller-manager
+    helm.sh/chart: chaos-mesh-2.6.4
+  name: chaos-controller-manager
+  namespace: chaos-mesh
 spec:
   replicas: 3
   selector:
     matchLabels:
+      app.kubernetes.io/component: controller-manager
+      app.kubernetes.io/instance: my-chaos-mesh
       app.kubernetes.io/name: chaos-mesh
-      app.kubernetes.io/instance: my-chaos-mesh
-      app.kubernetes.io/component: controller-manager
   template:
     metadata:
+      annotations:
+        rollme: Kwj9I
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        helm.sh/chart: chaos-mesh-2.6.4
-        app.kubernetes.io/name: chaos-mesh
+        app.kubernetes.io/component: controller-manager
         app.kubernetes.io/instance: my-chaos-mesh
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: chaos-mesh
         app.kubernetes.io/part-of: chaos-mesh
         app.kubernetes.io/version: 2.6.4
-        app.kubernetes.io/component: controller-manager
-      annotations:
-        rollme: Kwj9I
+        helm.sh/chart: chaos-mesh-2.6.4
     spec:
-      securityContext: {}
-      serviceAccountName: chaos-controller-manager
       containers:
-      - name: chaos-mesh
-        image: ghcr.io/chaos-mesh/chaos-mesh:v2.6.4
-        imagePullPolicy: IfNotPresent
-        resources:
-          limits: {}
-          requests:
-            cpu: 25m
-            memory: 256Mi
-        command:
+      - command:
         - /usr/local/bin/chaos-controller-manager
         env:
@@ -118,23 +109,46 @@
         - name: LEADER_ELECT_RETRY_PERIOD
           value: 2s
+        image: ghcr.io/chaos-mesh/chaos-mesh@sha256:<DIGEST>
+        imagePullPolicy: Always
+        name: chaos-mesh
+        ports:
+        - containerPort: 10250
+          name: webhook
+        - containerPort: 10080
+          name: http
+        - containerPort: 10081
+          name: pprof
+        - containerPort: 10082
+          name: ctrl
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 25m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: webhook-certs
-          mountPath: /etc/webhook/certs
+        - mountPath: /etc/webhook/certs
+          name: webhook-certs
           readOnly: true
-        - name: chaos-daemon-client-cert
-          mountPath: /etc/chaos-daemon/cert
+        - mountPath: /etc/chaos-daemon/cert
+          name: chaos-daemon-client-cert
           readOnly: true
-        - name: chaosd-client-cert
-          mountPath: /etc/chaosd/cert
+        - mountPath: /etc/chaosd/cert
+          name: chaosd-client-cert
           readOnly: true
-        ports:
-        - name: webhook
-          containerPort: 10250
-        - name: http
-          containerPort: 10080
-        - name: pprof
-          containerPort: 10081
-        - name: ctrl
-          containerPort: 10082
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+      serviceAccountName: chaos-controller-manager
+      automountServiceAccountToken: false
       volumes:
       - name: webhook-certs
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -33,4 +33,5 @@
         helm.sh/chart: chaos-mesh-2.6.4
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -121,4 +122,16 @@
         - containerPort: 10082
           name: ctrl
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 10080
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 10080
+          initialDelaySeconds: 10
+          periodSeconds: 10
         resources:
           limits:
@@ -147,8 +160,7 @@
           readOnly: true
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
       serviceAccountName: chaos-controller-manager
-      automountServiceAccountToken: false
       volumes:
       - name: webhook-certs
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -112,4 +112,10 @@
         image: ghcr.io/chaos-mesh/chaos-mesh@sha256:<DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 10080
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: chaos-mesh
         ports:
@@ -122,10 +128,4 @@
         - containerPort: 10082
           name: ctrl
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 10080
-          initialDelaySeconds: 10
-          periodSeconds: 10
         readinessProbe:
           httpGet:
```
</details>
