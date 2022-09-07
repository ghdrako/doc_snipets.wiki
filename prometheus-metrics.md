prometheus

Prometheus uses the **pulling** approach to metrics generation. That means that any system that produces metrics will run its own internal Prometheus client that keeps track of metrics.

The Prometheus server will pull periodically for metrics to all the configured applications that are collecting their metrics. These elements are called targets by Prometheus.

The easiest way to start a Prometheus server is to start the official Docker image.
1. set up the configuration in the ``prometheus.yml``
```
# my global config
global:
  scrape_interval: 15s # Set the scrape interval to every 15 seconds. Default is every 1 minute.
  # scrape_timeout is set to the global default (10s).
scrape_configs:
  # The job name is added as a label `job=<job_name>` to any timeseries scraped from this config.
  - job_name: "prometheus"
    # metrics_path defaults to '/metrics'
    # scheme defaults to 'http'.
    static_configs:
      # The target needs to point to your local IP address
      # 192.168.1.196 IS AN EXAMPLE THAT WON'T WORK IN YOUR SYSTEM
      - targets: ["192.168.1.196:8000"]
```
https://devopscube.com/setup-prometheus-monitoring-on-kubernetes/