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


### Costs
https://cloud.google.com/monitoring#pricing.
Free | incur costs once monthly limits have been exceeded
---- | ----
Cloud Debugger | Cloud Logging
Error Reporting | Cloud Monitoring
Cloud Profiler | Cloud Trace

Google Cloud operations suite is also capable of monitoring logging data for
your AWS accounts. You must associate your AWS resources with a Google
Cloud project. This project serves as a connector to AWS.

### Cloud Monitoring
* #### Groups
Resources such as VM instances, applications, and databases can be grouped into
logical groups. This allows us to manage them together and display them in dashboards.
* #### Dashboards
Dashboards allow us to give visibility to different metrics in a single pane of glass. We
can create multiple dashboards that contain charts based on predefined or user-defined
metrics. 
* #### Alerting policies
Alerting policies can be configured in order to create notifications when event and metric
thresholds are reached. The policies can have one or more conditions to trigger the alert
and will create an incident that is visible in the Cloud Monitoring console.
* #### Uptime checks
Uptime checks are used for checking the availability of your services from different locations
around the globe. They can be combined with alerting policies and are displayed in the
dashboards. Checks can be done using HTTP, HTTPS, or TCP, and are possible for URLs,
App Engine, Elastic Load Balancing (ELB), Kubernetes' load balancer service, and Amazon
EC2 and GCE instances. The probing interval can be set to 1, 5, 10, or 15 minutes

Remember that, for the uptime check to work, the firewall rules need to
be created. To check the IPs of the uptime servers, go to the uptime check
console and download the list of rules. 
 https://cloud.google.com/monitoring/uptime-checks/

* #### Monitoring agents
To get more out of Cloud Monitoring, a Monitoring agent can be installed on the instance
to collect additional metrics. By default, the Monitoring agent collects disk, CPU, network,
and process metrics; however, additional metrics can also be collected.
The Monitoring agent is a collectd-based agent that can be installed both on GCP and
AWS instances. The agent can be also configured to monitor many applications, including
the Apache web server, Tomcat, Kafka, Memcached, and Redis.
The installation of the agent on Linux is very straightforward and requires the following
two commands to be executed:
```
curl -sSO https://dl.google.com/cloudagents/add-monitoring-agent-repo.sh
sudo bash add-monitoring-agent-repo.sh --also-install
```
**To monitor the instance memory, you need to use the Monitoring agent!**

### Cloud Logging
It allows you to store and analyze
logs, as well as events coming from GCP and AWS. Based on the logs, alerts can be created.
It also provides a robust API, allowing logs to be both managed and injected. This means
that any third-party application can leverage Google Cloud's operations suite for logging
purposes. The gathered logs are visible in the Legacy Logs Viewer, where they can be
filtered and exported for further analysis or archival purposes, or integrated with third-
party solutions. 

* #### Legacy Logs Viewer
old from stackdriver but still avaliable

* #### Logs Explorer
With the Logs Explorer, you can choose to view the logs in two different scopes:
   * Scope by project – allows you to search and view logs from a single project
   * Scope by storage – allows you to view logs from a bucket that was used as a sink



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


