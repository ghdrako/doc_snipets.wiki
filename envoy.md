#### Build
* https://www.envoyproxy.io/docs/envoy/latest/start/building



https://www.envoyproxy.io/docs/envoy/latest/start/building is included. But the binary file's size is too large, 469MB.
Can you figure out how to make it smaller? Any suggestion is appreciated.
```
bazel --server_javabase=/usr/lib/jvm/java-11-amazon-corretto --host_jvm_args=-Djavax.net.ssl.trustStore=$CI_PROJECT_DIR/keystore.jks --host_jvm_args=-Djavax.net.ssl.trustStorePassword=changeit test  --jobs=16 -c opt --config=sizeopt --copt=-DENVOY_IGNORE_GLIBCXX_USE_CXX11_ABI_ERROR=1 --verbose_failures --distdir=$CI_PROJECT_DIR/ext/ --distdir=$CI_PROJECT_DIR/ext2/ --distdir=$CI_PROJECT_DIR/ext4/ --repository_cache=$CI_PROJECT_DIR/ext --repository_cache=$CI_PROJECT_DIR/ext2 --repository_cache=$CI_PROJECT_DIR/ext4 --linkopt=-Wl,--strip-all //test/...
```
Yeah, as you see, I built it by gitlab ci, an environment without internet access, downloading external dependencies manually.
I put external dependencies in ext, ext2, ext4. And I used llvm.

the easiest/most supported path for compiling is using the docker build container and the bazel targets, ie
```
$ ./ci/run_envoy_docker.sh './ci/do_ci.sh release.server_only'
```
which builds optimized, stripped bins for dist targets

the bazel target you are looking for for a single binary (non-contrib) is
```
$ bazel build ... --stripopt=--strip-all -c opt //source/exe:envoy-static.stripped
```
lmk if that helps - the dev docs are due some update in the near future


#### Envoy

[Envoy](https://www.envoyproxy.io/docs/envoy/latest/intro/intro) is a programmable L3/L4 and L7 proxy that powers today’s service mesh solutions including [Istio](https://istio.io/), [AWS App Mesh](https://aws.amazon.com/app-mesh/), [Consul Connect](https://www.consul.io/docs/connect/index.html), etc. At Envoy’s core lie several filters that provide a rich set of features for observing, securing, and routing network traffic to microservices.

Envoy exposes a set of APIs that let users and control planes statically and dynamically configure the proxy. By configuring a [Listener](https://www.envoyproxy.io/docs/envoy/latest/configuration/listeners/listeners), users can enable the flow of traffic through the proxy, and then enhance the data flow using several [Filters](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/arch_overview). Using a combination of these filters, Envoy can measure, transform, and perform higher order access control operations.
```
                     |                                 |
LISTENER <---data--->| |filter|-->|filter|-->|filter|  |<--data--> SERVICE
                     |    filter chain                 |
```
Listener allows Envoy to listen to network traffic at a [configured address](https://www.envoyproxy.io/docs/envoy/latest/api-v2/api/v2/lds.proto#envoy-api-field-listener-address). Each Listener then defines a [set of filters](https://www.envoyproxy.io/docs/envoy/latest/api-v2/api/v2/listener/listener.proto#envoy-api-msg-listener-filterchain) that sit in the data path, collectively forming a filter chain. By composing and arranging a set of filters, users can configure Envoy to translate protocol messages, generate statistics, perform RBAC, etc. Envoy provides numerous built-in filters, and it also provides APIs to let you create your own!


Types of Filters

Envoy currently provides 3 types of filters that form a hierarchical filter chain.
* Listener Filters
* Network Filters
* HTTP Filters

#### Listener Filters
[Listener Filters](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/listener_filters) access raw data and manipulate metadata of L4 connections during the initial (pre)connection phase. For example, the [TLS Inspector Filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/listener_filters/tls_inspector) identifies if a connection is TLS encrypted and parses the TLS metadata associated with the connection.
#### Network Filters
[Network Filters](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/network_filters) access and manipulate raw data on L4 connections i.e. TCP packets. For example, the [TCP Proxy Filter](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/tcp_proxy) routes client connection data to upstream hosts, and it also generates [connection statistics](https://www.envoyproxy.io/docs/envoy/latest/configuration/network_filters/tcp_proxy_filter#statistics).
#### HTTP Filters
[HTTP Filters](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/http_filters) operate at L7 and are optionally created by a final Network filter i.e. the [HTTP Connection Manager](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/http_connection_management). These filters access and manipulate HTTP requests and responses. For example, the [gRPC-JSON Transcoder Filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http_filters/grpc_json_transcoder_filter) exposes a REST API for a [gRPC](https://grpc.io/) backend and translates requests and responses into corresponding formats.

#### Benefits of Envoy Filters

As outlined earlier, Envoy filters provide several benefits to users.
* Firstly, one can create an intermediate layer to handle clients gracefully when communicating with an incompatible server.
* Next, you can measure the usage of APIs and services in a transparent and consistent manner.
* Third, the proxy can perform protocol translation, allowing different protocols to interoperate.
* Yet another benefit is that the proxy can make intelligent routing decisions (e.g. rate limiting) via a filter.
* Finally, these filters can share data among each other via a mechanism called [Filter State](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/data_sharing_between_filters). By sharing state, a filter like the [MySQL Filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/network_filters/mysql_proxy_filter) can share information about the resources accessed and the operations performed with another filter like the [RBAC Filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/network_filters/rbac_filter) to provide a [higher-order RBAC solution](https://www.envoyproxy.io/docs/envoy/latest/configuration/network_filters/mysql_proxy_filter#rbac-enforcement-on-table-accesses). Note that the current version of the MySQL filter relies on [Dynamic Metadata](https://www.envoyproxy.io/docs/envoy/latest/configuration/well_known_dynamic_metadata) to share state, which now stands deprecated in favor of Filter State.


#### Service
```
$sudo cat /etc/systemd/system/envoy.service
[Unit]
Description=Envoy Proxy
After=network.target

[Service]
User=envoy
Group=envoy
WorkingDirectory=/opt/envoy
ExecStart=/opt/envoy/bin/envoy -c /etc/envoy/envoy.yaml
Restart=on-failure

[Install]
WantedBy=multi-user.target
```