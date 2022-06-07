The main service offerings for API management on GCP are:
* API Gateway, 
* Cloud Endpoints, and 
* Apigee.

### API Gateway

### Cloud Endpoints
Cloud Endpoints is a distributed API management system that provides an API
console, hosting, logging, monitoring, and a few other features to manage and secure
APIs. It's a service proxy that uses Google's general-purpose Extensible Service Proxy
(ESP), based on NGINX or the newer ESPv2 (open sourced at https://github.
com/GoogleCloudPlatform/esp-v2), which is based on Envoy (https://
www.envoyproxy.io/docs/envoy/latest/). With ESPv2, you can use Cloud
Endpoints with any GCP compute service. When run with Kubernetes Engine, it gets
deployed as a side-car container in front of the API service application container. To
understand more about the Cloud Endpoints architecture, refer to https://cloud.
google.com/endpoints/docs/openapi/architecture-overview.