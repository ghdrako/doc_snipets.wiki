* https://github.com/envoyproxy/envoy/issues/10942
* https://www.reddit.com/r/PostgreSQL/comments/p2dsu0/ssl_termination_before_postgres_is_it_possible/
Envoy
* https://www.envoyproxy.io/docs/envoy/latest/start/install#install-envoy-on-rpm-based-distros
* https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_protocols/postgres
* https://stackoverflow.com/questions/77642200/configure-envoy-postgres-filter-with-upstream
* https://pgconf.ru/en/talk/1589167
features:
* Decode non SSL traffic, ignore SSL traffic
* Decode session information
* Capture transaction information, including commits and rollbacks
* Expose counters for different types of statements (INSERTs, SELECTs, DELETEs, UPDATEs, etc.)
* Count frontend, backend, and unknown messages
* Identify errors and backend responses

