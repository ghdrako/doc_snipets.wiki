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

#### Monitoring Postgres
* https://blog.devgenius.io/how-to-setup-grafana-with-postgresql-database-using-docker-compose-a-step-by-step-guide-e5a9cce90ba3
* https://github.com/guedim/grafana-postgres/blob/master/Readme.md
* https://www.linkedin.com/pulse/data-driven-database-management-monitoring-postgresql-pankaj-salunkhe
* https://fatdba.com/2021/03/24/how-to-monitor-your-postgresql-database-using-grafana-prometheus-postgres_exporter/
#### JVM monitoring
* https://stl.tech/blog/monitor-jvm-metrics-in-a-cloud-native-environment/
* https://betterprogramming.pub/how-to-monitor-a-spring-boot-app-with-prometheus-and-grafana-22e2338f97fc
* https://wkrzywiec.medium.com/how-to-set-up-monitoring-tools-for-java-application-322d14c191e4
* https://medium.com/@KisharaBuddika/monitoring-jvm-metrics-using-grafana-elasticsearch-telegraf-a543b0bbdb8