# case_094 · Deployment `my-sentry-relay`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 4 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 16, kics 19, kubescape 21 | False |
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,20 @@
 kind: Deployment
 metadata:
-  name: my-sentry-relay
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '25'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: my-sentry
+    app.kubernetes.io/managed-by: Helm
     chart: sentry-25.7.0
+    heritage: Helm
     release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    meta.helm.sh/release-name: my-sentry
-    meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '25'
+  name: my-sentry-relay
+  namespace: my-namespace
 spec:
+  replicas: 1
+  revisionHistoryLimit: 10
   selector:
     matchLabels:
@@ -20,11 +23,9 @@
       release: my-sentry
       role: relay
-  replicas: 1
-  revisionHistoryLimit: 10
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 3ea47406d7e6264babb4664d6016221d4409a6e110d5c923c37befec27d9d8ae
         checksum/relay: 8074a66c015a8309dc9bdef7524b89bb223749847663f454012dba4e7ed06cc3
-        checksum/config.yaml: 3ea47406d7e6264babb4664d6016221d4409a6e110d5c923c37befec27d9d8ae
       labels:
         app: my-sentry
@@ -33,38 +34,11 @@
     spec:
       affinity: null
-      initContainers:
-      - name: sentry-relay-init
-        image: getsentry/relay:24.7.1
-        imagePullPolicy: IfNotPresent
-        args:
-        - credentials
-        - generate
-        resources: {}
-        env:
+      automountServiceAccountToken: false
+      containers:
+      - env:
         - name: RELAY_PORT
           value: '3000'
-        volumeMounts:
-        - name: credentials
-          mountPath: /work/.relay
-        - name: config
-          mountPath: /work/.relay/config.yml
-          subPath: config.yml
-          readOnly: true
-      containers:
-      - name: sentry-relay
-        image: getsentry/relay:24.7.1
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 3000
-        env:
-        - name: RELAY_PORT
-          value: '3000'
-        volumeMounts:
-        - name: credentials
-          mountPath: /work/.relay
-        - name: config
-          mountPath: /work/.relay/config.yml
-          subPath: config.yml
-          readOnly: true
+        image: getsentry/relay@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -77,4 +51,7 @@
           successThreshold: 1
           timeoutSeconds: 2
+        name: sentry-relay
+        ports:
+        - containerPort: 3000
         readinessProbe:
           failureThreshold: 5
@@ -87,10 +64,70 @@
           successThreshold: 1
           timeoutSeconds: 2
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /work/.relay
+          name: credentials
+        - mountPath: /work/.relay/config.yml
+          name: config
+          readOnly: true
+          subPath: config.yml
+      initContainers:
+      - args:
+        - credentials
+        - generate
+        env:
+        - name: RELAY_PORT
+          value: '3000'
+        image: getsentry/relay@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: sentry-relay-init
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /work/.relay
+          name: credentials
+        - mountPath: /work/.relay/config.yml
+          name: config
+          readOnly: true
+          subPath: config.yml
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
       volumes:
-      - name: config
-        configMap:
+      - configMap:
+          defaultMode: 420
           name: my-sentry-relay
-          defaultMode: 420
-      - name: credentials
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: credentials
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,20 @@
 kind: Deployment
 metadata:
-  name: my-sentry-relay
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '25'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: my-sentry
+    app.kubernetes.io/managed-by: Helm
     chart: sentry-25.7.0
+    heritage: Helm
     release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    meta.helm.sh/release-name: my-sentry
-    meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '25'
+  name: my-sentry-relay
+  namespace: my-namespace
 spec:
+  replicas: 1
+  revisionHistoryLimit: 10
   selector:
     matchLabels:
@@ -20,11 +23,9 @@
       release: my-sentry
       role: relay
-  replicas: 1
-  revisionHistoryLimit: 10
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 3ea47406d7e6264babb4664d6016221d4409a6e110d5c923c37befec27d9d8ae
         checksum/relay: 8074a66c015a8309dc9bdef7524b89bb223749847663f454012dba4e7ed06cc3
-        checksum/config.yaml: 3ea47406d7e6264babb4664d6016221d4409a6e110d5c923c37befec27d9d8ae
       labels:
         app: my-sentry
@@ -33,38 +34,11 @@
     spec:
       affinity: null
-      initContainers:
-      - name: sentry-relay-init
-        image: getsentry/relay:24.7.1
-        imagePullPolicy: IfNotPresent
-        args:
-        - credentials
-        - generate
-        resources: {}
-        env:
+      automountServiceAccountToken: false
+      containers:
+      - env:
         - name: RELAY_PORT
           value: '3000'
-        volumeMounts:
-        - name: credentials
-          mountPath: /work/.relay
-        - name: config
-          mountPath: /work/.relay/config.yml
-          subPath: config.yml
-          readOnly: true
-      containers:
-      - name: sentry-relay
-        image: getsentry/relay:24.7.1
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 3000
-        env:
-        - name: RELAY_PORT
-          value: '3000'
-        volumeMounts:
-        - name: credentials
-          mountPath: /work/.relay
-        - name: config
-          mountPath: /work/.relay/config.yml
-          subPath: config.yml
-          readOnly: true
+        image: getsentry/relay@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -77,4 +51,7 @@
           successThreshold: 1
           timeoutSeconds: 2
+        name: sentry-relay
+        ports:
+        - containerPort: 3000
         readinessProbe:
           failureThreshold: 5
@@ -87,10 +64,68 @@
           successThreshold: 1
           timeoutSeconds: 2
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /work/.relay
+          name: credentials
+        - mountPath: /work/.relay/config.yml
+          name: config
+          readOnly: true
+          subPath: config.yml
+      initContainers:
+      - args:
+        - credentials
+        - generate
+        env:
+        - name: RELAY_PORT
+          value: '3000'
+        image: getsentry/relay@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: sentry-relay-init
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /work/.relay
+          name: credentials
+        - mountPath: /work/.relay/config.yml
+          name: config
+          readOnly: true
+          subPath: config.yml
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
+          defaultMode: 420
           name: my-sentry-relay
-          defaultMode: 420
-      - name: credentials
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: credentials
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -78,5 +78,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /work/.relay
@@ -110,5 +110,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /work/.relay
@@ -119,6 +119,6 @@
           subPath: config.yml
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -123,4 +123,6 @@
         seccompProfile:
           type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
       volumes:
       - configMap:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -121,8 +121,8 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
-        seLinuxOptions:
-          level: s0
       volumes:
       - configMap:
@@ -132,2 +132,30 @@
       - emptyDir: {}
         name: credentials
+  + networkPolicy:
+    apiVersion: networking.k8s.io/v1
+    kind: NetworkPolicy
+    metadata:
+      name: allow-my-sentry-relay
+      namespace: my-namespace
+    spec:
+      podSelector:
+        matchLabels:
+          app: my-sentry
+          release: my-sentry
+          role: relay
+      policyTypes:
+      - Ingress
+      - Egress
+      ingress:
+      - from:
+        - podSelector:
+            matchLabels:
+              app: my-sentry
+      egress:
+      - to:
+        - podSelector:
+            matchLabels:
+              app: my-sentry
+  + annotations:
+    container.apparmor.security.beta.kubernetes.io/sentry-relay: runtime/default
+    container.apparmor.security.beta.kubernetes.io/sentry-relay-init: runtime/default
```
</details>
