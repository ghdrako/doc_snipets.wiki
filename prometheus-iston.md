* https://istio.io/latest/docs/ops/integrations/prometheus/#option-1-metrics-merging
* https://github.com/prometheus-community/helm-charts

#### Metrics merging
When enabled, appropriate prometheus.io annotations will be added to all data plane pods to set up scraping. If these annotations already exist, they will be overwritten. With this option, the Envoy sidecar will merge Istio’s metrics with the application metrics. The merged metrics will be scraped from :15020/stats/prometheus.

This option exposes all the metrics in **plain text**. Not support TLS
.
If required, this feature can be disabled per workload by adding a `prometheus.istio.io/merge-metrics: "false"` annotation on a pod.

#### Customized scraping configurations
