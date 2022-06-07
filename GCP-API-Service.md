The main service offerings for API management on GCP are:
* API Gateway, 
* Cloud Endpoints, and 
* Apigee.

### API Gateway

### Cloud Endpoints
Cloud Endpoints is a distributed API management system that provides an API
console, hosting, logging, monitoring, and a few other features to manage and secure
APIs. It's a service proxy that uses Google's general-purpose Extensible Service Proxy
(ESP), based on NGINX or the newer ESPv2 (open sourced at https://github.com/GoogleCloudPlatform/esp-v2), 
which is based on Envoy (https://www.envoyproxy.io/docs/envoy/latest/). With ESPv2, you can use Cloud
Endpoints with any GCP compute service. When run with Kubernetes Engine, it gets
deployed as a side-car container in front of the API service application container. To
understand more about the Cloud Endpoints architecture, refer to https://cloud.google.com/endpoints/docs/openapi/architecture-overview.

### Apigee
API Gateway is a fully managed and serverless solution that provides
a single interface and secure access for multiple backend services. You start with an API
configuration, where you define a publicly available API endpoint that clients use and
a backend endpoint that the API uses to connect to backend services. The gateway is an
Envoy-based, scalable proxy that hosts the deployed API config. This service was created
to provide a more seamless API management experience. For example, with the following
three simple steps, an API Gateway instance can be created to manage the APIs of our
microservices deployment from the previous section:
1. Enable the service's API on GCP and create a gateway resource.
2. Upload an Open API 2.0 specification file with the gateway's address in the host field.
3. Deploy the API specification to the gateway.