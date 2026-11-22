# Change reports · px_large2_chain_secpatch

Allowed (security settings): securityContext, resources, livenessProbe, readinessProbe, startupProbe, imagePullPolicy, hostNetwork, hostPID, hostIPC, automountServiceAccountToken, annotations. Anything else is flagged for review.

| Case | Kind | Name | Gate v1 | Gate v2 | Changes | Flagged | First v2 reason |
|---|---|---|---|---|---|---|---|
| [case_001](case_001.md) | Deployment | my-guacamole-guacd | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_002](case_002.md) | Job | my-zammad-init-14c4ad06-2fb1-4665-af44-afab0cb319c1 | ACCEPT | ACCEPT | 19 | 0 |  |
| [case_003](case_003.md) | Job | my-spinnaker-spinnaker-cleanup-using-hal | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_004](case_004.md) | Ingress | my-apim3-gateway | DEFER | DEFER | 0 | 0 |  |
| [case_005](case_005.md) | Deployment | my-kubernetes-replicator | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_006](case_006.md) | Job | my-datahub-mysql-setup-job | ACCEPT | DEFER | 15 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_007](case_007.md) | Deployment | my-authentik-worker | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_008](case_008.md) | Pod | my-apisix-dashboard-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_009](case_009.md) | Deployment | my-lgtm-distributed-loki-distributor | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_010](case_010.md) | Deployment | my-prometheus-cloudwatch-exporter | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_011](case_011.md) | ServiceAccount | my-airflow-worker | DEFER | DEFER | 0 | 0 |  |
| [case_012](case_012.md) | Deployment | my-stackstorm-ha-st2api | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_013](case_013.md) | Deployment | my-mariadb-operator-webhook | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_014](case_014.md) | Deployment | my-sentry-metrics-consumer | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_015](case_015.md) | Deployment | my-spring-cloud-dataflow-skipper | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_016](case_016.md) | StatefulSet | my-step-certificates | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_017](case_017.md) | StatefulSet | my-sentry-sentry-redis-replicas | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_018](case_018.md) | StatefulSet | bytebase | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_019](case_019.md) | Deployment | my-lgtm-distributed-mimir-query-frontend | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_020](case_020.md) | ServiceAccount | my-argo-events-events-webhook | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_021](case_021.md) | Deployment | my-sentry-ingest-consumer-transactions | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_022](case_022.md) | Service | chaos-dashboard | DEFER | DEFER | 0 | 0 |  |
| [case_023](case_023.md) | Pod | airbyte-minio-create-bucket | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_024](case_024.md) | Deployment | my-cert-manager-webhook | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_025](case_025.md) | Deployment | my-wordpress | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_026](case_026.md) | StatefulSet | my-keycloakx | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_027](case_027.md) | DaemonSet | linkerd-cni | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_028](case_028.md) | Deployment | my-okteto-okteto-nginx-controller | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_029](case_029.md) | Deployment | my-nextcloud | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_030](case_030.md) | Deployment | my-stackstorm-ha-st2timersengine | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_031](case_031.md) | ServiceAccount | my-promtail | DEFER | DEFER | 0 | 0 |  |
| [case_032](case_032.md) | StatefulSet | my-redmine-postgresql | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_033](case_033.md) | Pod | my-home-assistant-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_034](case_034.md) | DaemonSet | my-node-feature-discovery-worker | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_035](case_035.md) | Deployment | my-sentry-snuba-spans-consumer | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_036](case_036.md) | Deployment | my-kibana-kibana | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_037](case_037.md) | Deployment | my-external-secrets-webhook | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_038](case_038.md) | Deployment | my-keel | ACCEPT | ACCEPT | 3 | 0 |  |
| [case_039](case_039.md) | Deployment | my-jellyfin | ACCEPT | ACCEPT | 16 | 0 |  |
| [case_040](case_040.md) | Pod | my-kyverno-admission-controller-metrics | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_041](case_041.md) | ServiceAccount | my-apisix-ingress-controller | DEFER | DEFER | 0 | 0 |  |
| [case_042](case_042.md) | ServiceAccount | my-sentry-rabbitmq | DEFER | DEFER | 0 | 0 |  |
| [case_043](case_043.md) | Deployment | gatekeeper-audit | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_044](case_044.md) | Deployment | my-datahub-datahub-gms | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_045](case_045.md) | Deployment | my-external-secrets | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_046](case_046.md) | Deployment | my-zabbix-zabbix-webservice | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_047](case_047.md) | Job | my-consul-consul-gateway-resources | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_048](case_048.md) | StatefulSet | my-dragonfly-redis-replicas | ACCEPT | ACCEPT | 2 | 0 |  |
| [case_049](case_049.md) | StatefulSet | my-hadoop-hadoop-hdfs-dn | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_050](case_050.md) | Deployment | longhorn-driver-deployer | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_051](case_051.md) | StatefulSet | my-lgtm-distributed-tempo-ingester | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_052](case_052.md) | Deployment | my-prometheus-adapter | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_053](case_053.md) | Job | my-vertical-pod-autoscaler-crds | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_054](case_054.md) | Pod | my-hydra-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_055](case_055.md) | Deployment | my-datadog-cluster-agent | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_056](case_056.md) | Deployment | my-stackstorm-ha-st2scheduler | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_057](case_057.md) | StatefulSet | my-nacos-mysql-primary | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_058](case_058.md) | StatefulSet | my-mail | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_059](case_059.md) | DaemonSet | aws-node | ACCEPT | ACCEPT | 31 | 0 |  |
| [case_060](case_060.md) | Deployment | my-snapshot-controller | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_061](case_061.md) | StatefulSet | my-sonarqube-postgresql | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_062](case_062.md) | ServiceAccount | argocd-server | DEFER | DEFER | 0 | 0 |  |
| [case_063](case_063.md) | StatefulSet | my-outline-redis-master | ACCEPT | ACCEPT | 15 | 0 |  |
| [case_064](case_064.md) | Deployment | my-pihole | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_065](case_065.md) | Deployment | my-apim3-portal | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_066](case_066.md) | StatefulSet | my-atlantis | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_067](case_067.md) | Deployment | my-sealed-secrets | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_068](case_068.md) | CronJob | kyverno-cleanup-update-requests | ACCEPT | DEFER | 6 | 1 | P1 changed outside security settings: $.spec.jobTemplate.spec.template |
| [case_069](case_069.md) | Job | istio-security-post-install | ACCEPT | DEFER | 6 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_070](case_070.md) | Deployment | my-kubeshark-hub | ACCEPT | ACCEPT | 3 | 0 |  |
| [case_071](case_071.md) | Deployment | my-mosquitto | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_072](case_072.md) | Deployment | my-verdaccio | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_073](case_073.md) | Deployment | my-redpanda-console | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_074](case_074.md) | Pod | my-guacamole-test-connection | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_075](case_075.md) | ServiceAccount | my-alertmanager | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_076](case_076.md) | StatefulSet | my-airflow-triggerer | ACCEPT | ACCEPT | 23 | 0 |  |
| [case_077](case_077.md) | StatefulSet | my-prometheus-thanos-store-gateway | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_078](case_078.md) | Pod | my-loki-stack-test | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_079](case_079.md) | Pod | my-vertical-pod-autoscaler-tests | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_080](case_080.md) | Deployment | my-sentry-snuba-transactions-consumer | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_081](case_081.md) | Deployment | my-sentry-billing-metrics-consumer | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_082](case_082.md) | DaemonSet | my-alloy | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_083](case_083.md) | Deployment | my-headlamp | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_084](case_084.md) | StatefulSet | my-lgtm-distributed-mimir-ingester | ACCEPT | DEFER | 8 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_085](case_085.md) | Service | my-airbyte-airbyte-connector-builder-server-svc | DEFER | DEFER | 0 | 0 |  |
| [case_086](case_086.md) | Deployment | my-mimir-distributed-query-scheduler | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_087](case_087.md) | ServiceAccount | my-nacos-mysql | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_088](case_088.md) | ServiceAccount | my-redpanda-console | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_089](case_089.md) | StatefulSet | my-hadoop-hadoop-hdfs-nn | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_090](case_090.md) | CronJob | my-matomo-archive | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_091](case_091.md) | Deployment | my-ambassador | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_092](case_092.md) | Deployment | my-kube-state-metrics | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_093](case_093.md) | Deployment | my-kubed | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_094](case_094.md) | ServiceAccount | my-airflow-scheduler | ACCEPT | ACCEPT | 1 | 0 |  |
| [case_095](case_095.md) | Deployment | helm-controller | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_096](case_096.md) | Deployment | my-prometheus-server | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_097](case_097.md) | StatefulSet | my-jaeger-cassandra | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_098](case_098.md) | Deployment | my-cluster-overprovisioner-default | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_099](case_099.md) | Deployment | kubewatcher | ACCEPT | DEFER | 7 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_100](case_100.md) | Deployment | my-datahub-acryl-datahub-actions | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_101](case_101.md) | Pod | my-mongo-express-tests | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_102](case_102.md) | Deployment | my-karpenter | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_103](case_103.md) | Pod | my-nats-test-request-reply | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_104](case_104.md) | Deployment | primera3par-csp | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_105](case_105.md) | StatefulSet | my-plane-ce-pgdb-wl | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_106](case_106.md) | Deployment | router | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_107](case_107.md) | StatefulSet | my-graylog-mongodb-arbiter | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_108](case_108.md) | Deployment | my-victoria-metrics-operator | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_109](case_109.md) | StatefulSet | my-camunda-platform-keycloak | ACCEPT | ACCEPT | 16 | 0 |  |
| [case_110](case_110.md) | Deployment | my-dagster-daemon | ACCEPT | ACCEPT | 25 | 0 |  |
| [case_111](case_111.md) | StatefulSet | user-placeholder | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_112](case_112.md) | Deployment | hub | ACCEPT | ACCEPT | 14 | 0 |  |
| [case_113](case_113.md) | Pod | my-vpa-test-create-vpa | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_114](case_114.md) | Deployment | my-grafana-operator | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_115](case_115.md) | StatefulSet | my-logstash-logstash | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_116](case_116.md) | Deployment | my-odoo | ACCEPT | ACCEPT | 9 | 0 |  |
| [case_117](case_117.md) | Job | my-step-certificates | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_118](case_118.md) | Deployment | collector | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_119](case_119.md) | Deployment | my-airflow-statsd | ACCEPT | ACCEPT | 10 | 0 |  |
| [case_120](case_120.md) | Ingress | my-apim3-api-management | DEFER | DEFER | 0 | 0 |  |
| [case_121](case_121.md) | DaemonSet | my-ceph-csi-rbd-nodeplugin | ACCEPT | ACCEPT | 40 | 0 |  |
| [case_122](case_122.md) | Deployment | my-jaeger-query | ACCEPT | ACCEPT | 20 | 0 |  |
| [case_123](case_123.md) | Deployment | my-metricbeat-kube-state-metrics | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_124](case_124.md) | StatefulSet | my-odoo-postgresql | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_125](case_125.md) | Job | my-vela-core-cluster-gateway-tls-secret-create | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_126](case_126.md) | CronJob | kyverno-cleanup-ephemeral-reports | ACCEPT | DEFER | 7 | 1 | P1 changed outside security settings: $.spec.jobTemplate.spec.template |
| [case_127](case_127.md) | Job | my-vela-core-admission-create | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_128](case_128.md) | Deployment | my-airbyte-server | ACCEPT | DEFER | 9 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_129](case_129.md) | Deployment | my-sentry-ingest-occurrences | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_130](case_130.md) | Deployment | kyverno-admission-controller | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_131](case_131.md) | Job | my-glasskube-operator-minio-post-job | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_132](case_132.md) | Pod | my-elasticsearch-xqrdu-test | ACCEPT | ACCEPT | 11 | 0 |  |
| [case_133](case_133.md) | ServiceAccount | my-argo-cd-argocd-repo-server | DEFER | DEFER | 0 | 0 |  |
| [case_134](case_134.md) | Deployment | my-tomcat | ACCEPT | ACCEPT | 2 | 0 |  |
| [case_135](case_135.md) | StatefulSet | my-victoria-metrics-cluster-vmstorage | ACCEPT | ACCEPT | 5 | 0 |  |
| [case_136](case_136.md) | Pod | my-airbyte-airbyte-bootloader | ACCEPT | ACCEPT | 13 | 0 |  |
| [case_137](case_137.md) | Deployment | my-haproxy | ACCEPT | ACCEPT | 12 | 0 |  |
| [case_138](case_138.md) | Pod | my-pgadmin4-test-connection | ACCEPT | DEFER | 11 | 0 | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |
| [case_139](case_139.md) | Pod | my-grafana-test | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_140](case_140.md) | Deployment | my-grafana-agent-operator | ACCEPT | ACCEPT | 7 | 0 |  |
| [case_141](case_141.md) | Deployment | my-oauth2-proxy | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_142](case_142.md) | Deployment | my-apim3-api | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_143](case_143.md) | Deployment | my-spring-cloud-dataflow-server | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_144](case_144.md) | Job | hook-image-awaiter | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_145](case_145.md) | Deployment | my-sentry-snuba-api | ACCEPT | ACCEPT | 8 | 0 |  |
| [case_146](case_146.md) | Job | my-kyverno-migrate-resources | ACCEPT | DEFER | 3 | 1 | P1 changed outside security settings: $.spec.template.metadata |
| [case_147](case_147.md) | Job | my-solr-operator-zookeeper-operator-pre-delete | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_148](case_148.md) | Deployment | my-lgtm-distributed-rollout-operator | ACCEPT | ACCEPT | 4 | 0 |  |
| [case_149](case_149.md) | Deployment | istio-galley | ACCEPT | ACCEPT | 6 | 0 |  |
| [case_150](case_150.md) | StatefulSet | my-mimir-distributed-alertmanager | ACCEPT | ACCEPT | 5 | 0 |  |
