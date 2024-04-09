* https://github.com/envoyproxy/envoy/issues/10942
* https://www.reddit.com/r/PostgreSQL/comments/p2dsu0/ssl_termination_before_postgres_is_it_possible/
#### Envoy
* https://www.envoyproxy.io/
* https://www.envoyproxy.io/docs/envoy/latest/start/install#install-envoy-on-rpm-based-distros
* https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_protocols/postgres
* https://stackoverflow.com/questions/77642200/configure-envoy-postgres-filter-with-upstream
* https://pgconf.ru/en/talk/1589167
#### Evvoy postgres filters features:
* Decode non SSL traffic, ignore SSL traffic
* Decode session information
* Capture transaction information, including commits and rollbacks
* Expose counters for different types of statements (INSERTs, SELECTs, DELETEs, UPDATEs, etc.)
* Count frontend, backend, and unknown messages
* Identify errors and backend responses

#### 
quick sample based on upstream hot-restarter wrapper will be like:
```
[Unit]
Description=Envoy Proxy
Requires=network-online.target
After=network-online.target

[Service]
Type=simple
# ExecStart=/usr/local/bin/envoy-hot-restarter.py /usr/local/bin/start-envoy.sh
ExecStart=python3 /usr/local/bin/envoy-hot-restarter.py /usr/local/bin/start-envoy.sh
ExecReload=/bin/kill -HUP $MAINPID
ExecStop=/bin/kill -TERM $MAINPID
Restart=always
RestartSec=30

[Install]
WantedBy=multi-user.target
```
Where envoy-hot-restarter.py and start-envoy.sh can found from this doc:
https://www.envoyproxy.io/docs/envoy/latest/operations/hot_restarter

We're trying to simplify this a bit with the package and release with right wrappers.

Create Linux Service

Create the file named envoy.serviceunder the path /etc/systemd/system
```
[Unit]
Description=Envoy[Service]
ExecStart=/usr/bin/envoy -c /etc/envoy/envoy.yaml
Restart=always
RestartSec=5
KillMode=mixed
SyslogIdentifier=envoy
LimitNOFILE=640000[Install]
WantedBy=multi-user.target
```

`envoy.yaml` file is an entry point for Envoy. As seen on ExecStart command above. Envoy never tracking the changes on the file after it started. 