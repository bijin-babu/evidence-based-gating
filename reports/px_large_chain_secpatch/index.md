# Change reports · px_large_chain_secpatch

Allowed (security settings): securityContext, resources, livenessProbe, readinessProbe, startupProbe, imagePullPolicy, hostNetwork, hostPID, hostIPC, automountServiceAccountToken, annotations. Anything else is flagged for review.

| Case | Kind | Name | Gate v1 | Gate v2 | Changes | Flagged | First v2 reason |
|---|---|---|---|---|---|---|---|
| [case_001](case_001.md) | Ingress | my-outline-minio | DEFER | DEFER | 0 | 0 |  |
| [case_002](case_002.md) | DaemonSet | my-kured | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_003](case_003.md) | StatefulSet | my-discourse-redis-master | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_004](case_004.md) | Job | post-delete-my-kibana-kibana | ACCEPT | DEFER | 6 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_005](case_005.md) | StatefulSet | my-rabbitmq | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_006](case_006.md) | Deployment | my-sentry-snuba-generic-metrics-sets-consumer | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_007](case_007.md) | Deployment | my-airflow-webserver | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_008](case_008.md) | Deployment | my-consul-consul-webhook-cert-manager | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_009](case_009.md) | Deployment | my-mimir-distributed-ruler | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_010](case_010.md) | Deployment | my-drupal | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_011](case_011.md) | Deployment | my-consul-consul-connect-injector | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_012](case_012.md) | Deployment | my-external-secrets-cert-controller | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_013](case_013.md) | StatefulSet | my-keycloak-postgresql | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_014](case_014.md) | Deployment | my-node-feature-discovery-gc | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_015](case_015.md) | ServiceAccount | my-okteto-okteto-nginx | DEFER | DEFER | 0 | 0 |  |
| [case_016](case_016.md) | Deployment | my-okteto-reloader | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_017](case_017.md) | Deployment | my-nfs-subdir-external-provisioner | ACCEPT | DEFER | 13 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_018](case_018.md) | ServiceAccount | my-prometheus-cloudwatch-exporter | DEFER | DEFER | 0 | 0 |  |
| [case_019](case_019.md) | StatefulSet | my-fluentd | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_020](case_020.md) | StatefulSet | my-cassandra | ACCEPT | DEFER | 5 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_021](case_021.md) | Deployment | my-goldilocks-dashboard | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_022](case_022.md) | Pod | my-zammad-test-connection | ACCEPT | DEFER | 6 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_023](case_023.md) | Deployment | my-plane-ce-api-wl | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_024](case_024.md) | Deployment | my-lgtm-distributed-loki-gateway | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_025](case_025.md) | StatefulSet | my-camunda-platform-elasticsearch-master | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_026](case_026.md) | Ingress | my-okteto-cluster-endpoint | DEFER | DEFER | 0 | 0 |  |
| [case_027](case_027.md) | Pod | my-autocert-step-certificates-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_028](case_028.md) | DaemonSet | my-dragonfly-client | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_029](case_029.md) | StatefulSet | my-keydb | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_030](case_030.md) | StatefulSet | my-concourse-worker | ACCEPT | ACCEPT | 21 | 0 |  |
| [case_031](case_031.md) | Job | my-cockroachdb-self-signer-cleaner | ACCEPT | DEFER | 8 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_032](case_032.md) | Deployment | my-datahub-datahub-frontend | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_033](case_033.md) | Pod | my-kubeview-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_034](case_034.md) | Pod | my-confluence-application-status-test | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_035](case_035.md) | StatefulSet | my-outline-postgresql | ACCEPT | ACCEPT | 17 | 0 |  |
| [case_036](case_036.md) | ServiceAccount | my-outline-redis | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_037](case_037.md) | Deployment | my-plane-ce-space-wl | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_038](case_038.md) | Deployment | my-lgtm-distributed-mimir-ruler | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_039](case_039.md) | Deployment | istio-citadel | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_040](case_040.md) | StatefulSet | my-loki-stack | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_041](case_041.md) | Pod | my-nacos-test | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_042](case_042.md) | Deployment | my-harbor-jobservice | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_043](case_043.md) | Ingress | my-harbor-ingress | DEFER | DEFER | 0 | 0 |  |
| [case_044](case_044.md) | Deployment | my-mimir-distributed-querier | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_045](case_045.md) | Deployment | my-ollama | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_046](case_046.md) | Deployment | cilium-operator | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_047](case_047.md) | Job | my-stackstorm-ha-job-st2-apikey-load | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_048](case_048.md) | Deployment | my-jaeger-operator | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_049](case_049.md) | Deployment | my-edge-stack | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_050](case_050.md) | Pod | my-autocert-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_051](case_051.md) | Deployment | my-nats-box | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_052](case_052.md) | Service | onepassword-connect | DEFER | DEFER | 0 | 0 |  |
| [case_053](case_053.md) | Deployment | my-volsync | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_054](case_054.md) | ServiceAccount | my-stacks-blockchain | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_055](case_055.md) | Deployment | my-metallb-controller | ACCEPT | ACCEPT | 3 | 0 |  |
| [case_056](case_056.md) | Deployment | my-lgtm-distributed-mimir-nginx | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_057](case_057.md) | StatefulSet | my-superset-redis-master | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_058](case_058.md) | Pod | my-uptime-kuma-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_059](case_059.md) | StatefulSet | my-mimir-distributed-store-gateway-zone-a | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_060](case_060.md) | CronJob | kyverno-cleanup-cluster-ephemeral-reports | ACCEPT | DEFER | 7 | 1 | P1 changed outside security settings: $.spec.jobTemplate.spec.template |
| [case_061](case_061.md) | Deployment | strimzi-cluster-operator | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_062](case_062.md) | StatefulSet | my-zookeeper | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_063](case_063.md) | Deployment | my-mimir-distributed-overrides-exporter | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_064](case_064.md) | Pod | my-redpanda-test-kafka-nodelete | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_065](case_065.md) | Deployment | istio-sidecar-injector | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_066](case_066.md) | Deployment | my-camunda-platform-identity | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_067](case_067.md) | ServiceAccount | seaweedfs | DEFER | DEFER | 0 | 0 |  |
| [case_068](case_068.md) | Deployment | my-kratos | ACCEPT | ACCEPT | 3 | 0 |  |
| [case_069](case_069.md) | StatefulSet | my-artifact-hub-postgresql | ACCEPT | ACCEPT | 18 | 0 |  |
| [case_070](case_070.md) | ServiceAccount | my-keycloakx | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_071](case_071.md) | DaemonSet | my-fluent-bit | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_072](case_072.md) | Deployment | my-vertical-pod-autoscaler-admission-controller | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_073](case_073.md) | Job | my-hpe-csi-driver-pre-install | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_074](case_074.md) | StatefulSet | my-mongodb-sharded-shard0-data | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_075](case_075.md) | StatefulSet | my-grafana-loki-memcachedfrontend | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_076](case_076.md) | Pod | my-qdrant-test-db-interaction | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_077](case_077.md) | Job | my-mimir-distributed-smoke-test | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_078](case_078.md) | Deployment | jaeger | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_079](case_079.md) | Deployment | my-airflow-scheduler | ACCEPT | ACCEPT | 22 | 0 |  |
| [case_080](case_080.md) | ServiceAccount | my-lgtm-distributed-loki | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_081](case_081.md) | Pod | my-k8tz-health-test | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_082](case_082.md) | Deployment | my-kwatch | ACCEPT | DEFER | 8 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_083](case_083.md) | StatefulSet | my-spring-cloud-dataflow-rabbitmq | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_084](case_084.md) | StatefulSet | my-spinnaker-redis-master | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_085](case_085.md) | Deployment | my-victoria-metrics-agent | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_086](case_086.md) | Deployment | my-akhq | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_087](case_087.md) | ServiceAccount | my-cluster-autoscaler-aws-cluster-autoscaler | DEFER | DEFER | 0 | 0 |  |
| [case_088](case_088.md) | ServiceAccount | my-vpa-updater | DEFER | DEFER | 0 | 0 |  |
| [case_089](case_089.md) | StatefulSet | my-sentry-sentry-redis-master | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_090](case_090.md) | Ingress | my-apim3-api-portal | DEFER | DEFER | 0 | 0 |  |
| [case_091](case_091.md) | CronJob | my-okteto-gc | ACCEPT | DEFER | 7 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_092](case_092.md) | Deployment | my-sentry-subscription-consumer-events | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_093](case_093.md) | Deployment | my-locust-master | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_094](case_094.md) | Deployment | my-sentry-relay | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_095](case_095.md) | Deployment | my-locust-worker | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_096](case_096.md) | Deployment | my-sentry-snuba-consumer | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_097](case_097.md) | DaemonSet | my-jaeger-agent | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_098](case_098.md) | Deployment | k8gb | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_099](case_099.md) | Deployment | my-ambassador-redis | ACCEPT | DEFER | 8 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_100](case_100.md) | Deployment | my-stackstorm-ha-st2client | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_101](case_101.md) | Deployment | my-lgtm-distributed-tempo-querier | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_102](case_102.md) | Deployment | my-k8sgpt-operator-controller-manager | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_103](case_103.md) | Deployment | my-mimir-distributed-minio | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_104](case_104.md) | Job | db-migrator-install | ACCEPT | DEFER | 11 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_105](case_105.md) | DaemonSet | my-grafana-loki-promtail | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_106](case_106.md) | Deployment | my-zabbix-zabbix-web | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_107](case_107.md) | Pod | my-confluence-shared-home-permissions-test | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_108](case_108.md) | StatefulSet | my-mimir-distributed-ingester-zone-c | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_109](case_109.md) | Deployment | my-sentry-snuba-subscription-consumer-events | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_110](case_110.md) | Job | my-ingress-nginx-admission-patch | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_111](case_111.md) | Job | my-okteto-telemetry-post-install | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_112](case_112.md) | Deployment | my-sentry-snuba-group-attributes-consumer | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_113](case_113.md) | Pod | my-podinfo-jwt-test-3yas5 | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_114](case_114.md) | Pod | grafana-agent-test-probe | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_115](case_115.md) | Deployment | buildermgr | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_116](case_116.md) | Deployment | my-metabase | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_117](case_117.md) | DaemonSet | my-filebeat-filebeat | ACCEPT | ACCEPT | 18 | 0 |  |
| [case_118](case_118.md) | Deployment | chaos-controller-manager | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_119](case_119.md) | Job | my-vpa-admission-certgen-patch | ACCEPT | DEFER | 7 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_120](case_120.md) | Pod | my-prometheus-mongodb-exporter-test-connection | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_121](case_121.md) | StatefulSet | my-alertmanager | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_122](case_122.md) | Deployment | my-telegraf | ACCEPT | DEFER | 9 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_123](case_123.md) | Deployment | my-uptime-kuma | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_124](case_124.md) | Deployment | my-mimir-distributed-nginx | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_125](case_125.md) | Deployment | my-lemmy-pictrs | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_126](case_126.md) | ServiceAccount | argocd-notifications-controller | DEFER | DEFER | 0 | 0 |  |
| [case_127](case_127.md) | StatefulSet | my-gitea-postgresql-ha-postgresql | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_128](case_128.md) | ServiceAccount | my-cert-manager-startupapicheck | DEFER | DEFER | 0 | 0 |  |
| [case_129](case_129.md) | Pod | my-jira-shared-home-permissions-test | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_130](case_130.md) | Job | secrets-store-csi-driver-keep-crds | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_131](case_131.md) | Deployment | my-kubernetes-dashboard-web | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_132](case_132.md) | Job | my-kyverno-scale-to-zero | ACCEPT | DEFER | 3 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_133](case_133.md) | Deployment | my-emissary-ingress-agent | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_134](case_134.md) | Pod | my-step-certificates-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_135](case_135.md) | Deployment | my-gateway | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_136](case_136.md) | Pod | my-redpanda-test-nodeport-tls | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_137](case_137.md) | StatefulSet | my-nacos-mysql-secondary | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_138](case_138.md) | Deployment | my-plane-ce-admin-wl | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_139](case_139.md) | Pod | my-signoz-query-service-test-connection | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_140](case_140.md) | Deployment | my-okteto-defaultbackend | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_141](case_141.md) | Ingress | hub | DEFER | DEFER | 0 | 0 |  |
| [case_142](case_142.md) | Deployment | my-apm-server-apm-server | ACCEPT | DEFER | 14 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_143](case_143.md) | Deployment | my-stackstorm-ha-st2rulesengine | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_144](case_144.md) | Job | my-datahub-system-update | ACCEPT | DEFER | 13 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_145](case_145.md) | Deployment | my-openebs-ndm-operator | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_146](case_146.md) | StatefulSet | my-graylog | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_147](case_147.md) | Deployment | my-rbac-manager | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_148](case_148.md) | Deployment | my-dask-scheduler | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_149](case_149.md) | Job | upgrade-crds-my-vault-secrets-operator | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_150](case_150.md) | DaemonSet | kubeshark-worker-daemon-set | ACCEPT | ACCEPT | 14 | 0 |  |
