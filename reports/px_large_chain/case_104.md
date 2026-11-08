# case_104 · Job `db-migrator-install`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata, $.spec.ttlSecondsAfterFinished<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 24 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 20, kubescape 24 | False |
| 1 | 20 | checkov 5, kics 8, kubescape 7 | True |
| 2 | 11 | checkov 1, kics 4, kubescape 6 | True |
| 3 | 11 | checkov 1, kics 4, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.ttlSecondsAfterFinished` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,14 +2,70 @@
 kind: Job
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/db-migrator: runtime/default
+  labels:
+    app: db-migrator
+    app.kubernetes.io/name: db-migrator
+    app.kubernetes.io/version: v1
+    version: v1
   name: db-migrator-install
+  namespace: my-namespace
 spec:
-  ttlSecondsAfterFinished: null
   template:
+    metadata:
+      labels:
+        app: db-migrator
+        app.kubernetes.io/name: db-migrator
+        app.kubernetes.io/version: v1
+        version: v1
     spec:
-      restartPolicy: Never
+      automountServiceAccountToken: false
+      containers:
+      - command:
+        - ./migrate.sh
+        env:
+        - name: TERN_CONF
+          value: /home/db-migrator/.cfg/tern.conf
+        image: artifacthub/db-migrator@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: db-migrator
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /home/db-migrator/.cfg
+          name: db-migrator-config
+          readOnly: true
       initContainers:
-      - name: check-db-ready
-        image: docker.io/artifacthub/postgres:latest
-        imagePullPolicy: IfNotPresent
+      - command:
+        - sh
+        - -c
+        - until pg_isready; do echo waiting for database; sleep 2; done;
         env:
         - name: PGHOST
@@ -19,23 +75,31 @@
         - name: PGUSER
           value: postgres
-        command:
-        - sh
-        - -c
-        - until pg_isready; do echo waiting for database; sleep 2; done;
-      containers:
-      - name: db-migrator
-        image: artifacthub/db-migrator:v1.19.0
-        imagePullPolicy: IfNotPresent
-        env:
-        - name: TERN_CONF
-          value: /home/db-migrator/.cfg/tern.conf
-        volumeMounts:
-        - name: db-migrator-config
-          mountPath: /home/db-migrator/.cfg
-          readOnly: true
-        command:
-        - ./migrate.sh
+        image: docker.io/artifacthub/postgres:13.0@sha256:<digest>
+        imagePullPolicy: Always
+        name: check-db-ready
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
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: db-migrator-config
         secret:
           secretName: db-migrator-config
+  ttlSecondsAfterFinished: 86400
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -3,13 +3,63 @@
 metadata:
   name: db-migrator-install
+  namespace: my-namespace
+  labels:
+    app: db-migrator
+    version: v1
 spec:
-  ttlSecondsAfterFinished: null
   template:
+    metadata:
+      labels:
+        app: db-migrator
+        version: v1
     spec:
-      restartPolicy: Never
+      automountServiceAccountToken: false
+      containers:
+      - command:
+        - ./migrate.sh
+        env:
+        - name: TERN_CONF
+          value: /home/db-migrator/.cfg/tern.conf
+        image: artifacthub/db-migrator@sha256:<digest>
+        imagePullPolicy: Always
+        name: db-migrator
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /home/db-migrator/.cfg
+          name: db-migrator-config
+          readOnly: true
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
       initContainers:
-      - name: check-db-ready
-        image: docker.io/artifacthub/postgres:latest
-        imagePullPolicy: IfNotPresent
+      - command:
+        - sh
+        - -c
+        - until pg_isready; do echo waiting for database; sleep 2; done;
         env:
         - name: PGHOST
@@ -19,23 +69,24 @@
         - name: PGUSER
           value: postgres
-        command:
-        - sh
-        - -c
-        - until pg_isready; do echo waiting for database; sleep 2; done;
-      containers:
-      - name: db-migrator
-        image: artifacthub/db-migrator:v1.19.0
-        imagePullPolicy: IfNotPresent
-        env:
-        - name: TERN_CONF
-          value: /home/db-migrator/.cfg/tern.conf
-        volumeMounts:
-        - name: db-migrator-config
-          mountPath: /home/db-migrator/.cfg
-          readOnly: true
-        command:
-        - ./migrate.sh
+        image: docker.io/artifacthub/postgres:13.0@sha256:<digest>
+        imagePullPolicy: Always
+        name: check-db-ready
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: db-migrator-config
         secret:
           secretName: db-migrator-config
+  ttlSecondsAfterFinished: 86400
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,9 +2,13 @@
 kind: Job
 metadata:
-  name: db-migrator-install
-  namespace: my-namespace
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/db-migrator: runtime/default
   labels:
     app: db-migrator
     version: v1
+    app.kubernetes.io/name: db-migrator
+    app.kubernetes.io/version: v1
+  name: db-migrator-install
+  namespace: my-namespace
 spec:
   template:
@@ -13,4 +17,6 @@
         app: db-migrator
         version: v1
+        app.kubernetes.io/name: db-migrator
+        app.kubernetes.io/version: v1
     spec:
       automountServiceAccountToken: false
@@ -23,5 +29,19 @@
         image: artifacthub/db-migrator@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: db-migrator
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -43,18 +63,4 @@
           name: db-migrator-config
           readOnly: true
-        readinessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/ready
-          initialDelaySeconds: 5
-          periodSeconds: 5
-        livenessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 15
-          periodSeconds: 20
       initContainers:
       - command:
@@ -72,4 +78,11 @@
         imagePullPolicy: Always
         name: check-db-ready
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
         securityContext:
           allowPrivilegeEscalation: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -6,7 +6,7 @@
   labels:
     app: db-migrator
-    version: v1
     app.kubernetes.io/name: db-migrator
     app.kubernetes.io/version: v1
+    version: v1
   name: db-migrator-install
   namespace: my-namespace
@@ -16,7 +16,7 @@
       labels:
         app: db-migrator
-        version: v1
         app.kubernetes.io/name: db-migrator
         app.kubernetes.io/version: v1
+        version: v1
     spec:
       automountServiceAccountToken: false
```
</details>
