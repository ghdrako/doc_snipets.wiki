* download https://prometheus.io/download/#prometheus
* https://www.digitalocean.com/community/tutorials/how-to-use-alertmanager-and-blackbox-exporter-to-monitor-your-web-server-on-ubuntu-16-04
* https://linuxczar.net/blog/2017/06/15/prometheus-histogram-2/ 
* https://grafana.com/grafana/dashboards/8670-cluster-cost-utilization-metrics/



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


Enable Scraping in Kubernetes:
Scraping is either enabled globally or explicitly.

For explicit scraping add the following annotation for Pods or services.
```
---
apiVersion: v1
kind: Service
metadata:
   name: my-service
   annotations:
     prometheus.io/scrape: "true"
     prometheus.io/path: "/metrics"            # optional
     prometheus.io/port: "9102"
```
Note that for Daemonsets you have to put the annotation in the template spec:
```
---
apiVersion: apps/v1beta2
kind: DaemonSet
spec:
  [...]
  template:
    metadata:
      [...]
      annotations:
        prometheus.io/scrape: 'true'
        prometheus.io/port: '9102'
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

#### Node exporter
Prometheus exporter for hardware and OS metrics exposed by *NIX kernels, written in Go with pluggable metric collectors.

* https://github.com/prometheus/node_exporter
* Download: https://prometheus.io/download/#node_exporter

#### Blackbox exporter
The blackbox exporter allows blackbox probing of endpoints over HTTP, HTTPS, DNS, TCP and ICMP.
* https://github.com/prometheus/blackbox_exporter
* Download: https://prometheus.io/download/#blackbox_exporter

#### Third-party exporters
https://prometheus.io/docs/instrumenting/exporters/#third-party-exporters

link | description
---  | -----
https://github.com/jonnenauha/prometheus_varnish_exporter | Varnish exporter for Prometheus
https://github.com/infinityworks/github-exporter | Prometheus GitHub Exporter
https://github.com/nlamirault/speedtest_exporter | Prometheus exporter for Speedtest metrics
https://github.com/V3ckt0r/fluentd_exporter | Prometheus exporter for Fluentd
https://github.com/pjhampton/kibana-prometheus-exporter | Prometheus metrics for Kibana
https://github.com/jonnenauha/prometheus_varnish_exporter | Varnish exporter for Prometheus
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

#### Layout
Data is organized into a series of directories (blocks) containing the data chunks, the LevelDB index for that data, a meta.json file with human-readable information about the block, and tombstones for data that's no longer required. Each one of these blocks represents a database.


### PromQL
```
http_requests_total
http_requests_total{job="apiserver", handler="/api/comments"}

# Range query for 5min
http_requests_total{job="apiserver", handler="/api/comments"}[5m]

# Pattern matching
http_requests_total{job=~".*server"}
http_requests_total{status!~"4.."}

# Aggregate and group by
sum(rate(http_requests_total[5m])) by (job)
sum by(a,b)(mymetric{field="value")

# Math
(instance_memory_limit_bytes - instance_memory_usage_bytes) / 1024 / 1024

# Top keys
topk(3, sum(rate(instance_cpu_time_ns[5m])) by (app, proc))

# Count and group
count(instance_cpu_time_ns) by (app)
```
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
#### Instant vectors
Instant vector selectors are named as such because they return a list of samples, relative to the query evaluation time, for the time series that match them. This list is called an instant vector, as it's a result at a given instant. A sample is a data point of a time series, composed of a value and a timestamp. This timestamp, in most cases, reflects the time when the scrape occurred and that value was ingested, with the exception of metrics pushed to the Pushgateway, which, due to their nature, will never have timestamps. However, if functions are applied or operations are performed on the time series, the timestamp for the instant vector samples will reflect the query time and not the ingested time.

The way instant vectors operate – by only returning the most recent samples relative to query time that match the selector - means that Prometheus will not return time series that are considered stale. A stale marker (a special kind of sample that marks that time series as stale) is inserted when either the originating target disappears from the discovery mechanism, or if they are not present in the scrape after the last successful one where they existed. A time series with a stale marker as its last sample will not be returned when using instant vector selectors.

Every example in the Label Matchers section was an instant vector selector, and so every result was an instant vector.


#### Range vectors
A range vector selector is similar to an instant vector selector, but it returns a set of samples for a given time range, for each time series that matches it. 

To define a range vector selector query, you have to set an instant vector selector and append a range using square brackets ``[ ]``.

Abbreviation | Unit
-- | --
s | Seconds
m | Minutes
h | Hours
d | Days
w | Weeks
y | Years

Example
```
http_requests_total{code="200"}[2m]
```
#### The offset modifier
The offset modifier allows you to query data in the past. This means that we can offset the query time of an instant or range vector selector relative to the current time. It is applied on a per-selector basis, which means that offsetting one selector but not another effectively unlocks the ability to compare current behavior with past behavior for each of the matched time series. To use this modifier, we need to specify it right after the selector and add the offset time.

Example
```
http_requests_total{code="200"}[2m] offset 1h
```

#### Subqueries
```
max_over_time(rate(http_requests_total{handler="/health", instance="172.17.0.9:8000"}[5m])[1h:1m])
```

Component | Description
rate(http_requests_total{handler="/health", instance="172.17.0.9:8000"}[5m]) | The inner query to be run, which in this case is aggregating five minutes' worth of data into an instant vector.
[1h | Just like a range vector selector, this defines the size of the range relative to the query evaluation time.
:1m] | The resolution step to use. If not defined, it defaults to the global evaluation interval
max_over_time | The subquery returns a range vector, which is now able to become the argument of this aggregation operation over time.


Subqueries are fairly expensive to evaluate, so it is strongly discouraged to use them for dashboarding, as recording rules would produce the same result given enough time. Similarly, they should not be used in recording rules for the same reason. Subqueries are best suited for exploratory querying, where it is not known in advance which aggregations are needed to be looked at over time.

#### Operators
PromQL allows the use of binary, vector matching, and aggregation operators.
* Binary operators
Example
we have the following instant vector:
```
process_open_fds{instance="172.17.0.10:8000", job="hey-service"} 8
process_open_fds{instance="172.17.0.11:8000", job="hey-service"} 23
```
To that, we apply a comparison operator such as the following:
```
process_open_fds{job="hey-service"} > 10
```
The result will be as follows:
```
process_open_fds{instance="172.17.0.11:8000", job="hey-service"} 23
```
This operation shows that we have effectively filtered the results of the instant vector, which is fundamental for alerting

Moreover, we can use the bool modifier to not only return all matched time series but also modify each returned sample to become 1 or 0, depending on whether the sample would be kept or dropped by the comparison operator.

Using the bool modifier is the only way to compare scalars; for example, ``42 == bool 42``.
Therefore, we can apply the same query with the bool modifier to our previous example:
```
process_open_fds{job="hey-service"} > bool 10
```
This would return the following:
```
process_open_fds{instance="172.17.0.10:8000", job="hey-service"} 0
process_open_fds{instance="172.17.0.11:8000", job="hey-service"} 1
```

#### Vector matching
Vector matching, as the name implies, is an operation only available between vectors.
* One-to-one
Since binary operators require two operands, as we described previously, when vectors of the same size and label set are located on each side of one operator, that is, one-to-one, samples with the exact same label/value pairs are matched together, while the metric name and all non-matching elements are dropped.
We'll start by using the following instant vectors:
```
node_filesystem_avail_bytes{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/Users"} 100397019136
node_filesystem_avail_bytes{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/data"} 14120038400
node_filesystem_size_bytes{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/Users"} 250685575168
node_filesystem_size_bytes{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/data"} 17293533184
```
We'll then apply the following operation:
```
node_filesystem_avail_bytes{} / node_filesystem_size_bytes{} * 100
```
This will return the resulting instant vector:
```
{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/Users"} 40.0489813060515
{instance="172.17.0.13:9100", job="node-exporter-service", mountpoint="/data"} 81.64923991971679
```
It might be useful to aggregate vectors with mismatching labels. In those situations, you can apply the ``ignoring`` keyword right after the binary operator to ignore the specified labels. Additionally, it is also possible to restrict which labels from both sides should be used in matching by using the on keyword after the binary operator.

* Many-to-one and one-to-many
to perform operations where the element of one side is matched with several elements on the other side of the operation.
If the higher cardinality is on the left-hand side of the operation, you can use the group_left modifier after either on or ignoring; if it's on the right-hand side, then group_right should be applied. The group_left operation is commonly used for its ability to copy labels over from the right side of the expression.
#### Logical operators
```
node_filesystem_size_bytes and node_filesystem_size_bytes < 200000
node_filesystem_avail_bytes > 200000 or node_filesystem_avail_bytes < 2500000
node_filesystem_avail_bytes unless node_filesystem_avail_bytes < 200000
```
the ``unless`` logical operator will return the elements from the first expression that do not match the label name/value pairs from the second. In set theory, this is called a complement. Practically speaking, this operator works in the opposite way to and, which means it can also be used as an ``if not``
statement.

#### Aggregation operators

Operator | Description | Requirements
sum | Sums the elements |  
min | Selects the minimum element |  
max | Selects the maximum element |  
avg | Calculates the average of the elements |  
stddev | Calculates the standard deviation of the elements |  
stdvar | Calculates the standard variance of the elements |  
count | Counts the number of elements |  
count_values | Counts the number of elements with the same value |  
bottomk | The lower k elements by sample | Requires the number of elements (k) as a scalar
topq | The higher k elements by sample value | Requires the number of elements (k) as a scalar
quantile | Calculates the quantile of the elements | Requires the quantile (0 ≤ φ ≤ 1) definition as a scalar

The operators that require a parameter (such as count_values, bottomk, topk, and quantile) need to specify it before the vector expression. There are two available modifiers to use in conjunction with aggregation operators that take a list of label names: without allows you to define which labels to aggregate away, effectively dropping those labels from the resulting vector, while by does exactly the opposite; that is, it allows you to specify which labels to keep from being aggregated. Only a single modifier can be used per aggregation operator. These modifiers will influence which dimensions will be aggregated by the operators.


rate - funkcja okresla szybkość jak przyrasta licznik w okineczasowym - srednia na sekunde w danym oknie czasowym. Sosuje sie na couterze bo on 
increase - jaki jest max w oknie czasowymw oknie czasow
```
sum by (app) (rate(message_executiuon_tiome_secound_count[1m]))   - to daje srednio na sekunde - czli przyrost w oknie czasowym
sum by (app) (increase(message_executiuon_tiome_secound_count[1m])) - przyrost w zdefiniowanym oknie tutaj okno jest w 1 minucie
```
```
sum(rate(http_requests_total[5m]))
sum by (handler) (rate(http_requests_total[5m]))
```

#### Functions https://prometheus.io/docs/prometheus/latest/querying/functions/
PromQL has almost 50 different functions for a variety of use cases, such as math; sorting; counter, gauge and histogram manipulation; label transformations; aggregations over time; type conversions; and finally, date and time functions.

#### Istio metrics
istio_requests_total
```
sum by (app) (increase(istio_requests_total {app='acp_service})[5m])) - przyrost requestow w okine 5 minutowej - ile przybywalo requestow na 5 minut
```
istio_request_duration_miillisecond_count - czas trwania zadania


#### Histogram z bucket  metric
```
sum(rate(http_request_duration_seconds_bucket{le="0.3"}[5m])) by (job)
```

#### Spring micrometer + Actuator
* https://micrometer.io/
* https://github.com/micrometer-metrics/micrometer
* https://productionready.dev/micrometer-i-jego-integracja-ze-spring-boot/