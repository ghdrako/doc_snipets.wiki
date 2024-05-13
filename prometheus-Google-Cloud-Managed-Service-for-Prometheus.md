* https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-managed
* https://cloud.google.com/stackdriver/docs/managed-prometheus#gmp-data-collection
* https://cloud.google.com/stackdriver/docs/managed-prometheus

You can use Managed Service for Prometheus in one of four modes: 
* with [managed data collection](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-managed), 
* with [self-deployed data collection](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-unmanaged), 
* with [the OpenTelemetry Collector](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-otel), or 
* with [the Ops Agent](https://cloud.google.com/monitoring/agent/ops-agent/prometheus).

Recomended ist first option. Managed Service for Prometheus offers an operator for managed data collection in Kubernetes environments.

Managed collection runs Prometheus-based collectors as a Daemonset and ensures scalability by only scraping targets on colocated nodes. You configure the collectors with lightweight custom resources to scrape exporters using [pull collection](https://prometheus.io/docs/introduction/faq/#why-do-you-pull-rather-than-push), then the collectors push the scraped data to the central data store Monarch. Google Cloud never directly accesses your cluster to pull or scrape metric data; your collectors push data to Google Cloud.

Operation of Prometheus—generating scrape configurations, scaling ingestion, scoping rules to the right data, and so forth—is fully handled by the Kubernetes operator. Scraping and rules are configured by using lightweight custom resources (CRs).

Quering CloudMonitoring by Grafana using PromQL
* https://cloud.google.com/stackdriver/docs/managed-prometheus/query
* https://cloud.google.com/monitoring/promql
* https://cloud.google.com/stackdriver/docs/managed-prometheus/best-practices/ingest-and-query