#### Client library
* https://prometheus.io/docs/instrumenting/clientlibs/
* https://prometheus.github.io/client_java/
* https://github.com/prometheus/client_python

#### Exporters
* MySQL Exporter
* Node Exporter
* HAProxy Exporter
* Consul exporter
* Memcached exporter
* AWS CloudWatch exporter
* Collectd exporter
* Graphite exporter
* InfluxDB exporter
* JMX exporter
* SNMP exporter
* StatsD exporter


Blackbox exporter

#### Alertmanager
* https://github.com/prometheus/alertmanager
* Download: https://prometheus.io/download/#alertmanager
```
$ amtool alert              # View all currently firing alerts
$ amtool -o extended alert  # View all currently firing alerts with extended output

# In addition to viewing alerts, you can use the rich query syntax  provided by Alertmanager:
$ amtool -o extended alert query alertname="Test_Alert" 
$ amtool -o extended alert query instance=~".+1"
$ amtool -o extended alert query alertname=~"Test.*" 

$ amtool silence add alertname=Test_Alert # Silence an alert
$ amtool silence query # View silences
$ amtool silence expire b3ede22e-ca14-4aa0-932c-ca2f3445f926 # Expire a silence

# Expire all silences matching a query:
$ amtool silence query instance=~".+0" 
$ amtool silence expire $(amtool silence -q query instance=~".+0")
$ amtool silence query instance=~".+0"

$ amtool silence expire $(amtool silence query -q) # Expire all silences
```