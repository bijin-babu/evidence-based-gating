# case_104 · Job `db-migrator-install`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata, $.spec.ttlSecondsAfterFinished<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.initContainers[0].image` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.ttlSecondsAfterFinished` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -3,13 +3,50 @@
 metadata:
   name: db-migrator-install
+  namespace: db-migrator
 spec:
-  ttlSecondsAfterFinished: null
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
+      containers:
+      - command:
+        - ./migrate.sh
+        env:
+        - name: TERN_CONF
+          value: /home/db-migrator/.cfg/tern.conf
+        image: artifacthub/db-migrator@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: db-migrator
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /home/db-migrator/.cfg
+          name: db-migrator-config
+          readOnly: true
+        resources:
+          requests:
+            memory: 64Mi
+            cpu: 250m
+          limits:
+            memory: 128Mi
+            cpu: 500m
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
@@ -19,23 +56,18 @@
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
+        image: docker.io/artifacthub/postgres:13.0
+        imagePullPolicy: Always
+        name: check-db-ready
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      restartPolicy: Never
       volumes:
       - name: db-migrator-config
         secret:
           secretName: db-migrator-config
+  ttlSecondsAfterFinished: 86400
```
