Most monitoring systems use a pushing mechanism where clients (applications /servers) are responsible for pushing their metric data to a centralized collection platform (server). In contrast to a “push” mechanic system, Prometheus is relying on targets (applications/servers) providing simple HTTP endpoints that its data retrieval workers can pull/scrape from.

* It works by pulling(scraping) real-time metrics from applications on a regular cadence by sending HTTP requests on metrics endpoints of applications.
* It gives the Client libraries that can be used to instrument custom applications including Go, Python, Ruby, Node.js, Java, .NET, Haskell, Erlang, and Rust.
* It collects data from application services and hosts, then compresses and stores them in a time-series database.
* For situations where pulling metrics is not feasible (e.g. short lived jobs) Prometheus provides a Pushgateway that allows applications to still push metric data if required.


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

The config file has two main sections. 
* The first with global indicates how often to scrape (to read information from the targets) and other general configuration values.
* The second, scrape_config, describes what to scrape from, and the main parameter is targets. Here, we need to configure all our targets. This one in particular needs to be described by its external IP, which will be the IP from your computer.

2. Start container
```
docker run -p 9090:9090  -v /full/path/to/file/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus
```
3. Querying Prometheus
Prometheus has its own query system, called PromQL.

```
rate(django_http_requests_latency_seconds_by_view_method_count[1m])
sum(rate(django_http_requests_latency_seconds_by_view_method_count[1m])) by (method)
histogram_quantile(0.95, rate(django_http_requests_latency_seconds_by_view_method_bucket[5m])) # plot histogram 0.95 quantile over a period of 5 minutes
```

#### Alerting https://prometheus.io/docs/alerting/latest/overview/



https://devopscube.com/setup-prometheus-monitoring-on-kubernetes/

## Basic loggin https://prometheus.io/docs/guides/basic-auth/
```
import getpass
import bcrypt

password = getpass.getpass("password: ")
hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
print(hashed_password.decode())
```
```
$ python3 gen-pass.py
```
web.yml
```
basic_auth_users:
    admin: $2b$12$hNf2lSsxfm0.i4a.1kVpSOVyBCfIB51VRjgBUyv6kdnyTlgWj81Ay
           $2b$12$8errM8Agm72K0oixYxnXnOwzwkKrrG6s.domrKXGI5zkQTMY1DZyS pko123
           $2a$12$KrF.TFtBNh0wEOF.L4yedOtI3ltketsp1IM8Ew0Du3kqRXrphpdO.
```
```
$ promtool check web-config web.yml
web.yml SUCCESS
```

### Configuring Prometheus
configuration file: prometheus.yml

```
Chapter 1: Installation and Getting Started
Listing 1.11: The default Prometheus configuration file
global:
scrape_interval: 15s
evaluation_interval: 15s
alerting:
alertmanagers:
-static_configs:
-targets:
# -alertmanager:9093
rule_files:
# -"first_rules.yml"
# -"second_rules.yml"
scrape_configs:
-job_name: 'prometheus'
static_configs:
-targets: ['localhost:9090']
```

### Scraping configuration 
* https://prometheus.io/docs/prometheus/latest/configuration/configuration/

Once you have configured one or more endpoints, you must scrap them from the Prometheus server.
```
scrape_configs:
  - job_name: prometheus
    static_configs:
      - targets: ['endpoint-host-or-ip:9090']
```

### Pushgateway
A pushgateway serves as an intermediary between jobs and Prometheus. The pushgateway gets metrics from these jobs and pushes them to the Prometheus server.
https://prometheus.io/docs/practices/pushing/

### Prometheus clients
You can use client libraries to expose metrics on an endpoint that can be scraped by Prometheus using HTTP requests.
There are several language options you can select. You can find a complete list at https://prometheus.io/docs/instrumenting/clientlibs/.
The idea behind the client libraries is to implement an endpoint that gets all the metrics that you need from the host and exposes them using HTTP. Then, Prometheus can scrap them by connecting to the endpoint through HTTP requests.

### Exporters
You can expose metrics from endpoints using exporters. These are pieces of software that have been developed either by the external community or the Prometheus GitHub organization – these are called official exporters.

You can find lists of all the available exporters at 
* https://prometheus.io/docs/instrumenting/exporters/ and 
* https://github.com/prometheus/prometheus/wiki/Default-port-allocations.

#### Exporters for messaging systems
To export messages from MQTT brokers using either https://github.com/inovex/mqtt_blackbox_exporter or https://github.com/hikhvar/mqtt2prometheus.
These exporters will let you subscribe to MQTT topics and expose them so that they canbbe scraped by Prometheus.

RabbitMQ, you can find the official exporter at https://www.rabbitmq.com/prometheus.html. This exporter doesn’t expose messages from devices. Instead, it provides the state of the RabbitMQ service by showing metrics such as queues, consumers, connections, and so on.


### Data model
Every metric has a metric name to identify it and can have one or many key/value pairs called labels.
```
<metric name>{<label name>=<label value>, ...}
```
A time series in Prometheus is represented as follows:
```
<metric_name>[{<label_1="value_1">,<label_N="value_N">}] <datapoint_numerical_value>
```
* Metric
metric name is nothing more than the value of a special label called "__name__". So, if you have a metric named "beverages_total", internally, it's represented as "__name__=beverages_total". Keep in mind that labels surrounded by "__" are internal to Prometheus, and any label prefixed with "__" is only available in some phases of the metrics collection cycle.

The combination of labels (key/values) and the metric name defines the identity of a time series.

Every metric name in Prometheus must match the following regular expression:
```
"[a-zA-Z_:][a-zA-Z0-9_:]*"
```
* Labels - Labels, or the key/value pairs associated with a certain metric, add dimensionality to the metrics. Using in PromQL


#### Metric types
* Counter
* Gauge
* Histogram
* summaries.

### Storage
Prometheus storage design is a combination of an index implementation using posting lists for all currently stored labels with their values, and its own time series data format.

The way Prometheus stores collected data locally can be seen as a three-part process.
* **Memmory** - The freshest batch of data is kept in memory for up to two hours. This includes one or more chunks of data that are gathered during the two-hour time window. This approach dramatically reduces disk I/O two fold; the most recent data is available in memory, making it blazingly fast to query; and the chunks of data are created in memory, avoiding constant disk writes.
* **Write ahead log** - a write-ahead log (WAL) in disk keeps the state of the in-memory data so that it can be replayed if Prometheus, for any reason, crashes or restarts.
* **Disk** - After the two-hour time window, the chunks get written to disk. These chunks are immutable and, even though data can be deleted, it's not an atomic operation. Instead, tombstone files are created with the information of the data that's no longer required.

### PromQL
* Selectors
* Label matchers
* Instant vectors
* Range vectors

#### Label matchers
Matchers are employed to restrict a query search to a specific set of label values. Four available label matcher operators: ``=, !=, =~, and !~``

Example
```
mode="idle", mode="iowait", mode="irq", mode="nice", mode="softirq", mode="steal", mode="user", mode="system"

node_cpu_seconds_total{cpu="0"}
node_cpu_seconds_total{cpu!="0"}
```
Operators ``=~ and !~`` are PromQL matchers for this operation and they both accept RE2 type regex syntax. 
```
node_cpu_seconds_total{mode=~"(system|user)"}
```
Prometheus provides a way to negate the regex matcher, by using ``!~``. This matcher excludes results that match the expression and allows all the remaining time series.
```
node_cpu_seconds_total{mode!~"(system|user)"}
```



#### Layout
Data is organized into a series of directories (blocks) containing the data chunks, the LevelDB index for that data, a meta.json file with human-readable information about the block, and tombstones for data that's no longer required. Each one of these blocks represents a database.


