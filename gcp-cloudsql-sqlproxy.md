* https://github.com/GoogleCloudPlatform/cloud-sql-proxy
* https://cloud.google.com/sql/docs/postgres/connect-auth-proxy#connect-unix

```
psql "host=127.0.0.1 sslmode=disable dbname=DB_NAME user=USERNAME"
```
Unix Socket
```
psql "sslmode=disable host=/cloudsql/INSTANCE_CONNECTION_NAME dbname=DB_NAME user=USERNAME"
```




```
cloud_sql_proxy -instances=<PROJECT_ID>:us-central1:staging=tcp:5432
```

* ``-instances``: Support comma-separated list of instances which can be exposed via TCP port or renaming the default Unix Domain Sockets.
* ``-ip_address_types``: A comman-delimited of preferred IP types for connecting to an instance. Like in our use-case we require CloudSQL Auth Proxy to connect to CloudSQL instances using private IP only.
* ``-use_http_health_check``: Instead of probing the TCP port on which CloudSQL proxy is listening, one can enable HTTP health checks for the proxy, including startup, liveness and readiness probing. Default health check port is 8090 but same can be configured using -health_check_port flag.