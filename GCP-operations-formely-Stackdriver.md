GCP operations

Operations suite (formerly Stackdriver), which provides a suite of monitoring and
troubleshooting services that will help operation teams to have everything
under control. 

It includes the following services:
* **Cloud Logging** This is a fully managed service that centralizes the log
management of your cloud infrastructure.
* **Cloud Monitoring** This is a fully managed service that centralizes
metrics collection and provides performance and health visibility of
your cloud infrastructure.
* **Cloud Trace** This is a fully managed service to collect application
latency data and provides near-real-time application performance
information.
* **Cloud Profiler** This is a fully managed service to measure code
performance and spot CPU and memory-intense processes inside your
application.
* **Cloud Debugger** This is a fully managed service to inspect the state of
a running application without stopping it.

### VPC Flow Logs
When you **enable VPC Flow Logs on your VPC subnet **,
you will be able to collect network traffic samples that are sent or received
by Compute Engine instances or Google Kubernetes Engine (GKE)
nodes. These logs are stored in Cloud Logging and can be used for network
monitoring, network forensics, security analysis, and much more. Flow logs
are aggregated by connection, and you can export them for further analysis.

VPC Flow Logs does not affect performance. However, a large number of logs may be
generated, which can result in increased costs.

### Firewall Rules Logging
This is an important operation for
keeping your infrastructure secure and monitored. In GCP, you can enable
firewall logging inside each **firewall rule**.


### VPC audit logs
