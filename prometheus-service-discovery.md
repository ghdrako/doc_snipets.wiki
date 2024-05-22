* Prometheus Service Discovery code base: https://github.com/prometheus/prometheus/tree/v2.46.0/discovery
* Prometheus HTTP service discovery documentation: https://prometheus.io/docs/prometheus/latest/http_sd/
* Pull Request to Prometheus implementing the http_sd provider: https://github.com/prometheus/prometheus/pull/8839



Each service discovery provider can be configured within a scrape job within a section named in the pattern
of <type>_sd_configs – for example, kubernetes_sd_configs or azure_sd_configs.

#### Kubernetes service discovery

##### Relabeling
In Prometheus, there are two types of relabeling: standard relabeling and metric relabeling. They both
serve distinct purposes and occur at different times in the process of performing a scrape.
Metric relabeling happens after a scrape occurs, but before the time series are stored in their chunks.
This is when time series can be dropped or modified based on various criteria. We’ll cover this in more
detail later when we discuss how to address issues of data cardinality within Prometheus.
Standard relabeling occurs before a target is scraped and is where we perform additional configuration
of our service discovery providers. It performs relabeling on discovered scrape targets to add additional
labels and filter the targets we want to scrape.

Avaliable labels: source: https://prometheus.io/docs/prometheus/latest/configuration/configuration/#endpoints

ServiceMonitor filters for a port named http-metrics in discovered endpoints. We
can see this take place in relabeling by using the __meta_kubernetes_endpoint_port_name
metadata label, which is only available during relabeling:
```
- source_labels: [__meta_kubernetes_endpoint_port_name]
regex: http-metrics
action: keep
```
By using relabel_config like this, we can explicitly keep endpoints with a port that matches
http-metrics. Implicitly, this means that any discovered endpoints with a port name that doesn’t
match will be dropped. 

Relabeling helps add labels to discovered targets. 

Label is overwritten during relabeling. We can see this occurring here:
```
- source_labels: [__meta_kubernetes_service_label_jobLabel]
regex: (.+)
target_label: job
replacement: ${1}
action: replace
```
During this stage of relabeling, Prometheus takes the value of the jobLabel label on the discovered
service and places it in the job label on the Prometheus scrape target. 

