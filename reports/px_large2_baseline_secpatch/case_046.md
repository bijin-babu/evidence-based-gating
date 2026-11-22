# case_046 · Deployment `my-zabbix-zabbix-webservice`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container zabbix-webservice: securityContext
- container zabbix-webservice: resources
- container zabbix-webservice: livenessProbe
- container zabbix-webservice: readinessProbe
- container zabbix-webservice: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,8 +34,18 @@
       containers:
       - name: zabbix-webservice
-        resources: {}
-        securityContext: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         image: zabbix/zabbix-web-service:ubuntu-6.0.8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: ZBX_ALLOWEDIP
@@ -45,3 +55,21 @@
           containerPort: 10053
           protocol: TCP
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 10053
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 10053
+          initialDelaySeconds: 30
+          periodSeconds: 10
       imagePullSecrets: null
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
