* https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-managed


You can use Managed Service for Prometheus in one of four modes: 
* with [managed data collection](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-managed), 
* with [self-deployed data collection](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-unmanaged), 
* with [the OpenTelemetry Collector](https://cloud.google.com/stackdriver/docs/managed-prometheus/setup-otel), or 
* with [the Ops Agent](https://cloud.google.com/monitoring/agent/ops-agent/prometheus).


Managed collection runs Prometheus-based collectors as a Daemonset and ensures scalability by only scraping targets on colocated nodes. You configure the collectors with lightweight custom resources to scrape exporters using [pull collection](https://prometheus.io/docs/introduction/faq/#why-do-you-pull-rather-than-push), then the collectors push the scraped data to the central data store Monarch. Google Cloud never directly accesses your cluster to pull or scrape metric data; your collectors push data to Google Cloud