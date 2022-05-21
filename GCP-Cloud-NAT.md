Cloud NAT ([network address translation](https://www.wikipedia.org/wiki/Network_address_translation)) lets certain resources without external IP addresses create outbound connections to the internet.

Cloud NAT provides outgoing connectivity for the following resources:
* Compute Engine virtual machine (VM) instances without external IP addresses
* Private Google Kubernetes Engine (GKE) clusters
* Cloud Run instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)
* Cloud Functions instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)
* App Engine standard environment instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)