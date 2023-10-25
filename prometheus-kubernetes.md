* https://prometheus.io/docs/prometheus/1.8/configuration/configuration/
* https://prometheus.io/docs/prometheus/latest/configuration/configuration/#relabel_config
* https://prometheus.io/docs/prometheus/latest/configuration/configuration/#kubernetes_sd_config


* https://kevinfeng.github.io/post/kubernetes-sd-in-prometheus/ - przeczytac !!!
* https://rtfm.co.ua/en/kubernetes-monitoring-with-prometheus-exporters-a-service-discovery-and-its-roles/#pod_role - przeczytac !!!

### kubernetes_sd_configs

The kubernetes_sd_configs configuration describes how to retrieve the list of targets to scrape using the [Kubernetes REST API](https://kubernetes.io/docs/concepts/overview/kubernetes-api/). Kubernetes has a component called API server that exposes a REST API that lets end-users, different parts of your cluster, and external components communicate with one another.

To discover targets, multiple roles can be chosen.



```

- job_name: 'kubernetes-pods'       
      kubernetes_sd_configs:       
      - role: pod
````
The config means pull metrics from ``https://${POD_IP}:${POD_PORT}/metrics`` of all the pods in kubernetes, where POD_IP and POD_PORT can be found 
in pod spec. This works in theory but practically, we don’t want to scrape from all the pods and sometimes it provides metrics in specific 
port and path. How do we implement a switch for scraping and specify 
scrape address for each pod? The answer is **relabelling**


```
- job_name: 'kubernetes-pods'       
      kubernetes_sd_configs:       
      - role: pod       
      relabel_configs:       
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]         
        action: keep         
        regex: true       
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]         
        action: replace         
        target_label: __metrics_path__         
        regex: (.+)       
      - source_labels: [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]         
        action: replace         
        regex: ([^:]+)(?::\d+)?;(\d+)         
        replacement: $1:$2         
        target_label: __address__       
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scheme]         
        action: replace         
        target_label: __scheme__         
        regex: (.+)
```

>First of all, we can use it by special pod annotations:


```
1 annotations:   
2   "prometheus.io/scrape":"true", 3
3   "prometheus.io/path":"/mypath/metrics", 
4   "prometheus.io/port":"8080",   
5   "prometheus.io/scheme":"http"
```

Labels begin with ``__`` are special labels used inside prometheus. The scrape address will be represents by ``${__scheme__}://${__address__}/${__metrics_path__}`` which is ``http://${POD_IP}:8080/mypath/metrics</``. Labels begin with ``__meta_kubernetes_pod_annotation`` represent pod annotations, and relabel_configs works one by one:

<ol>
<li>Continue if <code>prometheus.io/scrape</code> is set to true, else ignore the pod;</li>
<li>Replace value of <code>__metrics_path__</code>by value of <code>prometheus.io/path</code>;</li>
<li>Change port in <code>__address__</code> by value of <code>prometheus.io/port</code>;</li>
<li>Replace value of <code>__scheme__</code>by value of <code>prometheus.io/scheme</code>;</li>
</ol>


Explanation
```
- source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]         
        action: keep         
        regex: true     
```
Scrapowane sa tylko nody ktore maja taka anotacje
```
...
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
```




For other resources like nodes, services or endpoints, it works the same way as pods. The details of configuration can be found at https://prometheus.io/docs/prometheus/latest/configuration/configuration/#kubernetes_sd_config</code>.

Kubernetes SD in Prometheus has a collection of so-called “roles”, which defines how to collect and display metrics. Each Role has its own set of labels which you already know from the [official documentation](https://prometheus.io/docs/prometheus/latest/configuration/configuration/#kubernetes_sd_config). The ones that interest you are:
* service: will find and return each Service and its Port
* pod: will find pods and return its containers as targets to grab metrics from
* endpoints: will create targets from each Endpoint for each Service found in a cluster

Some examples can be found below:
* [endpoints](https://phoenixnap.com/kb/prometheus-kubernetes-monitoring#htoc-scrape-apiserver)
* [service](https://phoenixnap.com/kb/prometheus-kubernetes-monitoring#htoc-check-your-os-version)
* [pod](https://phoenixnap.com/kb/prometheus-kubernetes-monitoring#htoc-pod-role)

The difference between roles is not only in how targets are discovered but also in which labels are automatically attached to those targets. For example, with role node each target has a label called ``__meta_kubernetes_node_name`` that contains the name of the node object, which is not available with role pod. With role pod each target has a label called ``__meta_kubernetes_pod_name`` that contains the name of the pod object, which is not available with role node.

The nice thing about the role endpoints is that Prometheus provides different labels depending on the target: if it’s a pod, then the labels provided are those of the role pod, if it’s a service, then those of the role service. In addition, there’s also a set of extra labels that are available independently from the target.



#### Service monitoring
```
  # Example scrape config for probing services via the Blackbox Exporter.
  #
  # The relabeling allows the actual service scrape endpoint to be configured
  # for all or only some services.
  - job_name: "kubernetes-services"

    metrics_path: /probe
    params:
      module: [http_2xx]

    kubernetes_sd_configs:
      - role: service

    relabel_configs:
      # Example relabel to probe only some services that have "example.io/should_be_probed = true" annotation
      #  - source_labels: [__meta_kubernetes_service_annotation_example_io_should_be_probed]
      #    action: keep
      #    regex: true
      - source_labels: [__address__]
        target_label: __param_target
      - target_label: __address__
        replacement: blackbox-exporter.example.com:9115
      - source_labels: [__param_target]
        target_label: instance
      - action: labelmap
        regex: __meta_kubernetes_service_label_(.+)
      - source_labels: [__meta_kubernetes_namespace]
        target_label: namespace
      - source_labels: [__meta_kubernetes_service_name]
        target_label: service
```

#### Seldon

https://docs.seldon.io/projects/seldon-core/en/latest/analytics/analytics.html