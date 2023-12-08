```
$ docker volume create grafana-storage
|$ docker run -d --name=grafana -p 3000:3000 \
-v grafana-storage:/var/lib/grafana grafana/Grafana
```

* https://grafana.com/docs/grafana/latest/setup-grafana/configure-grafana/