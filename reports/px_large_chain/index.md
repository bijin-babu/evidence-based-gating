# Change reports · px_large_chain

Allowed (security settings): securityContext, resources, livenessProbe, readinessProbe, startupProbe, imagePullPolicy, hostNetwork, hostPID, hostIPC, automountServiceAccountToken, annotations. Anything else is flagged for review.

| Case | Kind | Name | Gate v1 | Gate v2 | Changes | Flagged | First v2 reason |
|---|---|---|---|---|---|---|---|
| [case_001](case_001.md) | Ingress | my-outline-minio | ACCEPT | DEFER | 5 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_002](case_002.md) | DaemonSet | my-kured | ACCEPT | DEFER | 15 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_003](case_003.md) | StatefulSet | my-discourse-redis-master | ACCEPT | DEFER | 17 | 12 | P1 namespace changed: $.metadata.namespace |
| [case_004](case_004.md) | Job | post-delete-my-kibana-kibana | ACCEPT | DEFER | 20 | 10 | P1 changed outside security settings: $.spec.template.metadata, $.spec |
| [case_005](case_005.md) | StatefulSet | my-rabbitmq | DEFER | DEFER | 21 | 15 | P1 namespace changed: $.metadata.namespace |
| [case_006](case_006.md) | Deployment | my-sentry-snuba-generic-metrics-sets-consumer | ACCEPT | DEFER | 32 | 15 | P1 selector changed: $.spec.selector.matchLabels.app, $.spec.selector. |
| [case_007](case_007.md) | Deployment | my-airflow-webserver | DEFER | DEFER | 58 | 36 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_008](case_008.md) | Deployment | my-consul-consul-webhook-cert-manager | ACCEPT | DEFER | 24 | 10 | P1 namespace changed: $.metadata.namespace |
| [case_009](case_009.md) | Deployment | my-mimir-distributed-ruler | ACCEPT | DEFER | 9 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_010](case_010.md) | Deployment | my-drupal | ACCEPT | DEFER | 21 | 13 | P1 namespace changed: $.metadata.namespace |
| [case_011](case_011.md) | Deployment | my-consul-consul-connect-injector | ACCEPT | DEFER | 20 | 10 | P1 namespace changed: $.metadata.namespace |
| [case_012](case_012.md) | Deployment | my-external-secrets-cert-controller | DEFER | DEFER | 11 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_013](case_013.md) | StatefulSet | my-keycloak-postgresql | ACCEPT | DEFER | 16 | 11 | P1 namespace changed: $.metadata.namespace |
| [case_014](case_014.md) | Deployment | my-node-feature-discovery-gc | ACCEPT | DEFER | 13 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_015](case_015.md) | ServiceAccount | my-okteto-okteto-nginx | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_016](case_016.md) | Deployment | my-okteto-reloader | DEFER | DEFER | 13 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_017](case_017.md) | Deployment | my-nfs-subdir-external-provisioner | DEFER | DEFER | 24 | 10 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_018](case_018.md) | ServiceAccount | my-prometheus-cloudwatch-exporter | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_019](case_019.md) | StatefulSet | my-fluentd | ACCEPT | DEFER | 12 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_020](case_020.md) | StatefulSet | my-cassandra | DEFER | DEFER | 42 | 37 | P1 namespace changed: $.metadata.namespace |
| [case_021](case_021.md) | Deployment | my-goldilocks-dashboard | DEFER | DEFER | 9 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_022](case_022.md) | Pod | my-zammad-test-connection | ACCEPT | DEFER | 9 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_023](case_023.md) | Deployment | my-plane-ce-api-wl | DEFER | DEFER | 25 | 18 | P1 namespace changed: $.metadata.namespace |
| [case_024](case_024.md) | Deployment | my-lgtm-distributed-loki-gateway | ACCEPT | DEFER | 11 | 1 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_025](case_025.md) | StatefulSet | my-camunda-platform-elasticsearch-master | DEFER | DEFER | 22 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_026](case_026.md) | Ingress | my-okteto-cluster-endpoint | ACCEPT | DEFER | 2 | 1 | P1 changed outside security settings: $.spec.rules[0].http.paths[0].pa |
| [case_027](case_027.md) | Pod | my-autocert-step-certificates-test-connection | DEFER | DEFER | 9 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_028](case_028.md) | DaemonSet | my-dragonfly-client | DEFER | DEFER | 23 | 10 | P1 namespace changed: $.metadata.namespace |
| [case_029](case_029.md) | StatefulSet | my-keydb | DEFER | DEFER | 19 | 3 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_030](case_030.md) | StatefulSet | my-concourse-worker | DEFER | DEFER | 30 | 3 | P1 container image changed: $.spec.template.spec.containers[0].image,  |
| [case_031](case_031.md) | Job | my-cockroachdb-self-signer-cleaner | DEFER | DEFER | 14 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_032](case_032.md) | Deployment | my-datahub-datahub-frontend | DEFER | DEFER | 48 | 35 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_033](case_033.md) | Pod | my-kubeview-test-connection | DEFER | DEFER | 14 | 3 | P1 container image changed: $.spec.containers[0].image |
| [case_034](case_034.md) | Pod | my-confluence-application-status-test | DEFER | DEFER | 11 | 3 | P1 container command/args changed: $.spec.containers[0].command[2] |
| [case_035](case_035.md) | StatefulSet | my-outline-postgresql | DEFER | DEFER | 23 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_036](case_036.md) | ServiceAccount | my-outline-redis | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_037](case_037.md) | Deployment | my-plane-ce-space-wl | DEFER | DEFER | 21 | 11 | P1 namespace changed: $.metadata.namespace |
| [case_038](case_038.md) | Deployment | my-lgtm-distributed-mimir-ruler | ACCEPT | DEFER | 8 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_039](case_039.md) | Deployment | istio-citadel | DEFER | DEFER | 20 | 11 | P1 changed outside security settings: $.apiVersion, $.spec.template.sp |
| [case_040](case_040.md) | StatefulSet | my-loki-stack | ACCEPT | DEFER | 24 | 10 | P1 namespace changed: $.metadata.namespace |
| [case_041](case_041.md) | Pod | my-nacos-test | DEFER | DEFER | 11 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_042](case_042.md) | Deployment | my-harbor-jobservice | DEFER | DEFER | 18 | 12 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_043](case_043.md) | Ingress | my-harbor-ingress | ACCEPT | DEFER | 4 | 1 | P1 changed outside security settings: $.spec.tls[0].secretName |
| [case_044](case_044.md) | Deployment | my-mimir-distributed-querier | ACCEPT | DEFER | 6 | 2 | P1 namespace changed: $.metadata.namespace |
| [case_045](case_045.md) | Deployment | my-ollama | DEFER | DEFER | 22 | 3 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_046](case_046.md) | Deployment | cilium-operator | ACCEPT | DEFER | 7 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_047](case_047.md) | Job | my-stackstorm-ha-job-st2-apikey-load | DEFER | DEFER | 25 | 10 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_048](case_048.md) | Deployment | my-jaeger-operator | DEFER | DEFER | 16 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_049](case_049.md) | Deployment | my-edge-stack | ACCEPT | DEFER | 21 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_050](case_050.md) | Pod | my-autocert-test-connection | DEFER | DEFER | 11 | 3 | P1 container image changed: $.spec.containers[0].image |
| [case_051](case_051.md) | Deployment | my-nats-box | ACCEPT | DEFER | 9 | 1 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_052](case_052.md) | Service | onepassword-connect | ACCEPT | DEFER | 7 | 7 | P1 namespace changed: $.metadata.namespace |
| [case_053](case_053.md) | Deployment | my-volsync | ACCEPT | DEFER | 21 | 8 | P1 container image changed: $.spec.template.spec.containers[0].image,  |
| [case_054](case_054.md) | ServiceAccount | my-stacks-blockchain | ACCEPT | DEFER | 3 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_055](case_055.md) | Deployment | my-metallb-controller | ACCEPT | DEFER | 6 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_056](case_056.md) | Deployment | my-lgtm-distributed-mimir-nginx | ACCEPT | DEFER | 9 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_057](case_057.md) | StatefulSet | my-superset-redis-master | DEFER | DEFER | 17 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_058](case_058.md) | Pod | my-uptime-kuma-test-connection | DEFER | DEFER | 14 | 3 | P1 container image changed: $.spec.containers[0].image |
| [case_059](case_059.md) | StatefulSet | my-mimir-distributed-store-gateway-zone-a | ACCEPT | DEFER | 9 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_060](case_060.md) | CronJob | kyverno-cleanup-cluster-ephemeral-reports | ACCEPT | DEFER | 12 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_061](case_061.md) | Deployment | strimzi-cluster-operator | DEFER | DEFER | 31 | 20 | P1 namespace changed: $.metadata.namespace |
| [case_062](case_062.md) | StatefulSet | my-zookeeper | ACCEPT | DEFER | 10 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_063](case_063.md) | Deployment | my-mimir-distributed-overrides-exporter | DEFER | DEFER | 9 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_064](case_064.md) | Pod | my-redpanda-test-kafka-nodelete | DEFER | DEFER | 25 | 9 | P1 namespace changed: $.metadata.namespace |
| [case_065](case_065.md) | Deployment | istio-sidecar-injector | DEFER | DEFER | 19 | 12 | P1 changed outside security settings: $.apiVersion, $.spec.template.sp |
| [case_066](case_066.md) | Deployment | my-camunda-platform-identity | DEFER | DEFER | 34 | 27 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_067](case_067.md) | ServiceAccount | seaweedfs | ACCEPT | DEFER | 3 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_068](case_068.md) | Deployment | my-kratos | DEFER | DEFER | 8 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_069](case_069.md) | StatefulSet | my-artifact-hub-postgresql | DEFER | DEFER | 43 | 19 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/i |
| [case_070](case_070.md) | ServiceAccount | my-keycloakx | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_071](case_071.md) | DaemonSet | my-fluent-bit | DEFER | DEFER | 9 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_072](case_072.md) | Deployment | my-vertical-pod-autoscaler-admission-controller | DEFER | DEFER | 14 | 3 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_073](case_073.md) | Job | my-hpe-csi-driver-pre-install | DEFER | DEFER | 19 | 6 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_074](case_074.md) | StatefulSet | my-mongodb-sharded-shard0-data | ACCEPT | DEFER | 17 | 12 | P1 namespace changed: $.metadata.namespace |
| [case_075](case_075.md) | StatefulSet | my-grafana-loki-memcachedfrontend | DEFER | DEFER | 14 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_076](case_076.md) | Pod | my-qdrant-test-db-interaction | ACCEPT | DEFER | 9 | 1 | P1 container image changed: $.spec.containers[0].image |
| [case_077](case_077.md) | Job | my-mimir-distributed-smoke-test | DEFER | DEFER | 21 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_078](case_078.md) | Deployment | jaeger | DEFER | DEFER | 17 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_079](case_079.md) | Deployment | my-airflow-scheduler | DEFER | DEFER | 40 | 11 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_080](case_080.md) | ServiceAccount | my-lgtm-distributed-loki | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_081](case_081.md) | Pod | my-k8tz-health-test | DEFER | DEFER | 11 | 3 | P1 container image changed: $.spec.containers[0].image |
| [case_082](case_082.md) | Deployment | my-kwatch | DEFER | DEFER | 11 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_083](case_083.md) | StatefulSet | my-spring-cloud-dataflow-rabbitmq | ACCEPT | DEFER | 26 | 20 | P1 namespace changed: $.metadata.namespace |
| [case_084](case_084.md) | StatefulSet | my-spinnaker-redis-master | DEFER | DEFER | 35 | 18 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_085](case_085.md) | Deployment | my-victoria-metrics-agent | DEFER | DEFER | 21 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_086](case_086.md) | Deployment | my-akhq | DEFER | DEFER | 23 | 13 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_087](case_087.md) | ServiceAccount | my-cluster-autoscaler-aws-cluster-autoscaler | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_088](case_088.md) | ServiceAccount | my-vpa-updater | ACCEPT | ACCEPT | 2 | 0 |  |
| [case_089](case_089.md) | StatefulSet | my-sentry-sentry-redis-master | DEFER | DEFER | 38 | 24 | P1 namespace changed: $.metadata.namespace |
| [case_090](case_090.md) | Ingress | my-apim3-api-portal | DEFER | DEFER | 7 | 4 | P1 changed outside security settings: $.spec.rules[0].http.paths[0].ba |
| [case_091](case_091.md) | CronJob | my-okteto-gc | ACCEPT | DEFER | 17 | 8 | P1 environment variables changed/removed: $.spec.jobTemplate.spec.temp |
| [case_092](case_092.md) | Deployment | my-sentry-subscription-consumer-events | DEFER | DEFER | 24 | 9 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_093](case_093.md) | Deployment | my-locust-master | DEFER | DEFER | 17 | 1 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_094](case_094.md) | Deployment | my-sentry-relay | ACCEPT | DEFER | 23 | 6 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_095](case_095.md) | Deployment | my-locust-worker | ACCEPT | DEFER | 17 | 1 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_096](case_096.md) | Deployment | my-sentry-snuba-consumer | DEFER | DEFER | 20 | 6 | P1 changed outside security settings: $.spec.template.spec.affinity |
| [case_097](case_097.md) | DaemonSet | my-jaeger-agent | DEFER | DEFER | 17 | 3 | P1 volume mounts changed/removed: $.spec.template.spec.containers[0].v |
| [case_098](case_098.md) | Deployment | k8gb | DEFER | DEFER | 23 | 12 | P1 namespace changed: $.metadata.namespace |
| [case_099](case_099.md) | Deployment | my-ambassador-redis | DEFER | DEFER | 15 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_100](case_100.md) | Deployment | my-stackstorm-ha-st2client | ACCEPT | DEFER | 17 | 4 | P1 container image changed: $.spec.template.spec.containers[0].image,  |
| [case_101](case_101.md) | Deployment | my-lgtm-distributed-tempo-querier | DEFER | DEFER | 17 | 2 | P1 namespace changed: $.metadata.namespace |
| [case_102](case_102.md) | Deployment | my-k8sgpt-operator-controller-manager | DEFER | DEFER | 20 | 5 | P1 changed outside security settings: $.spec.template.spec.+ networkPo |
| [case_103](case_103.md) | Deployment | my-mimir-distributed-minio | DEFER | DEFER | 33 | 17 | P1 changed outside security settings: $.spec.strategy.rollingUpdate.ma |
| [case_104](case_104.md) | Job | db-migrator-install | ACCEPT | DEFER | 17 | 4 | P1 changed outside security settings: $.spec.template.metadata, $.spec |
| [case_105](case_105.md) | DaemonSet | my-grafana-loki-promtail | DEFER | DEFER | 14 | 8 | P1 namespace changed: $.metadata.namespace |
| [case_106](case_106.md) | Deployment | my-zabbix-zabbix-web | DEFER | DEFER | 15 | 7 | P1 changed outside security settings: $.spec.template.spec.affinity, $ |
| [case_107](case_107.md) | Pod | my-confluence-shared-home-permissions-test | DEFER | DEFER | 14 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_108](case_108.md) | StatefulSet | my-mimir-distributed-ingester-zone-c | ACCEPT | DEFER | 10 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_109](case_109.md) | Deployment | my-sentry-snuba-subscription-consumer-events | DEFER | DEFER | 22 | 6 | P1 changed outside security settings: $.spec.template.spec.affinity |
| [case_110](case_110.md) | Job | my-ingress-nginx-admission-patch | DEFER | DEFER | 8 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_111](case_111.md) | Job | my-okteto-telemetry-post-install | ACCEPT | DEFER | 14 | 6 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_112](case_112.md) | Deployment | my-sentry-snuba-group-attributes-consumer | DEFER | DEFER | 29 | 13 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/c |
| [case_113](case_113.md) | Pod | my-podinfo-jwt-test-3yas5 | ACCEPT | DEFER | 13 | 3 | P1 container command/args changed: $.spec.containers[0].command[2] |
| [case_114](case_114.md) | Pod | grafana-agent-test-probe | DEFER | DEFER | 14 | 4 | P1 container image changed: $.spec.containers[0].image, $.spec.initCon |
| [case_115](case_115.md) | Deployment | buildermgr | ACCEPT | DEFER | 24 | 9 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/i |
| [case_116](case_116.md) | Deployment | my-metabase | DEFER | DEFER | 19 | 7 | P1 namespace changed: $.metadata.namespace |
| [case_117](case_117.md) | DaemonSet | my-filebeat-filebeat | DEFER | DEFER | 38 | 19 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/i |
| [case_118](case_118.md) | Deployment | chaos-controller-manager | ACCEPT | DEFER | 15 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_119](case_119.md) | Job | my-vpa-admission-certgen-patch | DEFER | DEFER | 11 | 3 | P1 container command/args changed: $.spec.template.spec.containers[0]. |
| [case_120](case_120.md) | Pod | my-prometheus-mongodb-exporter-test-connection | DEFER | DEFER | 13 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_121](case_121.md) | StatefulSet | my-alertmanager | ACCEPT | DEFER | 12 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_122](case_122.md) | Deployment | my-telegraf | DEFER | DEFER | 13 | 3 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/v |
| [case_123](case_123.md) | Deployment | my-uptime-kuma | DEFER | DEFER | 21 | 4 | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $ |
| [case_124](case_124.md) | Deployment | my-mimir-distributed-nginx | DEFER | DEFER | 12 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_125](case_125.md) | Deployment | my-lemmy-pictrs | DEFER | DEFER | 31 | 17 | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $ |
| [case_126](case_126.md) | ServiceAccount | argocd-notifications-controller | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_127](case_127.md) | StatefulSet | my-gitea-postgresql-ha-postgresql | ACCEPT | DEFER | 13 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_128](case_128.md) | ServiceAccount | my-cert-manager-startupapicheck | ACCEPT | DEFER | 2 | 1 | P1 namespace changed: $.metadata.namespace |
| [case_129](case_129.md) | Pod | my-jira-shared-home-permissions-test | ACCEPT | DEFER | 15 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_130](case_130.md) | Job | secrets-store-csi-driver-keep-crds | DEFER | DEFER | 11 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_131](case_131.md) | Deployment | my-kubernetes-dashboard-web | DEFER | DEFER | 10 | 2 | P1 container image changed: $.spec.template.spec.containers[0].image |
| [case_132](case_132.md) | Job | my-kyverno-scale-to-zero | DEFER | DEFER | 16 | 9 | P1 namespace changed: $.metadata.namespace |
| [case_133](case_133.md) | Deployment | my-emissary-ingress-agent | ACCEPT | DEFER | 10 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_134](case_134.md) | Pod | my-step-certificates-test-connection | DEFER | DEFER | 9 | 3 | P1 namespace changed: $.metadata.namespace |
| [case_135](case_135.md) | Deployment | my-gateway | DEFER | DEFER | 13 | 4 | P1 namespace changed: $.metadata.namespace |
| [case_136](case_136.md) | Pod | my-redpanda-test-nodeport-tls | DEFER | DEFER | 21 | 6 | P1 namespace changed: $.metadata.namespace |
| [case_137](case_137.md) | StatefulSet | my-nacos-mysql-secondary | DEFER | DEFER | 25 | 11 | P1 namespace changed: $.metadata.namespace |
| [case_138](case_138.md) | Deployment | my-plane-ce-admin-wl | ACCEPT | DEFER | 25 | 14 | P1 namespace changed: $.metadata.namespace |
| [case_139](case_139.md) | Pod | my-signoz-query-service-test-connection | ACCEPT | DEFER | 12 | 2 | P1 container image changed: $.spec.containers[0].image |
| [case_140](case_140.md) | Deployment | my-okteto-defaultbackend | ACCEPT | DEFER | 12 | 6 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_141](case_141.md) | Ingress | hub | ACCEPT | DEFER | 6 | 4 | P1 changed outside security settings: $.spec.defaultBackend, $.spec.ru |
| [case_142](case_142.md) | Deployment | my-apm-server-apm-server | DEFER | DEFER | 32 | 13 | P1 changed outside security settings: $.spec.+   networkPolicy |
| [case_143](case_143.md) | Deployment | my-stackstorm-ha-st2rulesengine | DEFER | DEFER | 20 | 6 | P1 container image changed: $.spec.template.spec.containers[0].image,  |
| [case_144](case_144.md) | Job | my-datahub-system-update | DEFER | DEFER | 75 | 58 | P1 changed outside security settings: $.spec.template.metadata |
| [case_145](case_145.md) | Deployment | my-openebs-ndm-operator | DEFER | DEFER | 22 | 10 | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $ |
| [case_146](case_146.md) | StatefulSet | my-graylog | DEFER | DEFER | 23 | 9 | P1 environment variables changed/removed: $.spec.template.spec.contain |
| [case_147](case_147.md) | Deployment | my-rbac-manager | DEFER | DEFER | 17 | 7 | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/i |
| [case_148](case_148.md) | Deployment | my-dask-scheduler | DEFER | DEFER | 20 | 2 | P1 changed outside security settings: $.spec.template.spec.+ networkPo |
| [case_149](case_149.md) | Job | upgrade-crds-my-vault-secrets-operator | DEFER | DEFER | 17 | 5 | P1 namespace changed: $.metadata.namespace |
| [case_150](case_150.md) | DaemonSet | kubeshark-worker-daemon-set | ACCEPT | DEFER | 24 | 10 | P1 namespace changed: $.metadata.namespace |
