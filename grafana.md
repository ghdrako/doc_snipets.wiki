```
$ docker volume create grafana-storage
|$ docker run -d --name=grafana -p 3000:3000 \
-v grafana-storage:/var/lib/grafana grafana/Grafana
```

* https://grafana.com/docs/grafana/latest/setup-grafana/configure-grafana/


#### Connecting Grafana to a Data Source
```
version: ‘3’
services:
grafana:
image: “grafana/grafana:${GRAF_TAG-latest}”
ports:
- “3000:3000”
volumes:
- “${PWD-.}/grafana:/var/lib/grafana”
prometheus:
image: “prom/prometheus:${PROM_TAG-latest}”
ports:
- “9090:9090”
volumes:
- “${PWD-.}/prometheus:/etc/prometheus”
```

#### Dashboards
* https://grafana.com/grafana/dashboards/

#### Plugins

#### Monitoring Linux
* https://grafana.com/docs/grafana-cloud/send-data/metrics/metrics-prometheus/prometheus-config-examples/docker-compose-linux/
* https://medium.com/@mefengl/unknown-title-95cb5a15ce83
* https://github.com/mefengl/example-monitoring
