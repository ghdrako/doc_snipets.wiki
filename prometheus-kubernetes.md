* https://prometheus.io/docs/prometheus/1.8/configuration/configuration/
* https://prometheus.io/docs/prometheus/latest/configuration/configuration/#relabel_config
* https://prometheus.io/docs/prometheus/latest/configuration/configuration/#kubernetes_sd_config


* https://kevinfeng.github.io/post/kubernetes-sd-in-prometheus/ - przeczytac !!!

### Simple config
```

- job_name: 'kubernetes-pods'       
      kubernetes_sd_configs:       
      - role: pod
````
The config means pull metrics from ``https://${POD_IP}:${POD_PORT}/metrics`` of all the pods in kubernetes, where POD_IP and POD_PORT can be found 
in pod spec. This works in theory but practically, we don’t want to scrape from all the pods and sometimes it provides metrics in specific 
port and path. How do we implement a switch for scraping and specify 
scrape address for each pod? The answer is **relabelling**


