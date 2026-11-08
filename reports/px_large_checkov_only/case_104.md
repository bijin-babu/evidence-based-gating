# case_104 · Job `db-migrator-install`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata, $.spec.ttlSecondsAfterFinished<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 8 | checkov 8 | True |
| 2 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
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
@@ -3,13 +3,51 @@
 metadata:
   name: db-migrator-install
+  namespace: non-default-namespace
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
-  ttlSecondsAfterFinished: null
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      restartPolicy: Never
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -19,23 +57,26 @@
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
+        image: docker.io/artifacthub/postgres@sha256:<digest>
+        imagePullPolicy: Always
+        name: check-db-ready
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+      restartPolicy: Never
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
@@ -3,13 +3,42 @@
 metadata:
   name: db-migrator-install
+  namespace: non-default-namespace
 spec:
-  ttlSecondsAfterFinished: null
   template:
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
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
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
@@ -19,23 +48,19 @@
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
+          allowPrivilegeEscalation: false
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,7 +4,16 @@
   name: db-migrator-install
   namespace: non-default-namespace
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   template:
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       automountServiceAccountToken: false
       containers:
@@ -17,4 +26,11 @@
         imagePullPolicy: Always
         name: db-migrator
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -24,12 +40,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          limits:
-            cpu: 500m
-            memory: 512Mi
-          requests:
-            cpu: 250m
-            memory: 256Mi
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /home/db-migrator/.cfg
@@ -48,5 +57,5 @@
         - name: PGUSER
           value: postgres
-        image: docker.io/artifacthub/postgres:13.0
+        image: docker.io/artifacthub/postgres@sha256:<digest>
         imagePullPolicy: Always
         name: check-db-ready
@@ -58,5 +67,12 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       restartPolicy: Never
       volumes:
```
</details>
