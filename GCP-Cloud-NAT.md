Cloud NAT ([network address translation](https://www.wikipedia.org/wiki/Network_address_translation)) lets certain resources without external IP addresses create outbound connections to the internet.
Cloud NAT is a regional self-scaling service that's fully managed by Google. 


Cloud NAT provides outgoing connectivity for the following resources:
* Compute Engine virtual machine (VM) instances without external IP addresses
* Private Google Kubernetes Engine (GKE) clusters
* Cloud Run instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)
* Cloud Functions instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)
* App Engine standard environment instances through [Serverless VPC Access](https://cloud.google.com/vpc/docs/configure-serverless-vpc-access)

Google Cloud recommends using Cloud NAT when you have many private VMs that need to access public
services such as public repositories or upgrades. Cloud NAT can also be
used even for one private VM. Therefore, Cloud NAT works as a gateway
for your VMs that perform source NAT (SNAT).

_**Whenever a Cloud Router performs a NAT operation that is translating the private IP**_
_**address into a public one and vice versa, the entire process is composed of two different**_
_**stages.**_
_**For the outbound traffic, the translation is performed on the source IP address (private to**_
_**public), and we call it SNAT. For the return packets, it is the destination IP address that is**_
_**translated (public to private), and that is what we call DNAT.**_

Cloud NAT embeds Cloud Router to route outbound traffic out of one GCP
region. It is a regional service and works in a fully distributed manner as it
is a software-defined network (SDN) component. 

```
gcloud compute networks subnets create privatesubnet \
--network=privatenetwork --region=europe-west1 \
--range=10.0.0.0/24 --enable-private-ip-google-access  #create a subnet named privatesubnet and attach it to the privatenetwork VPC network. 

gcloud compute instances create default-us-vm \
--zone=us-central1-a --network=default                # create a new GCE instance in default network

gcloud compute instances create mynet-us-vm \
--zone=us-central1-a --network=mynetwork             # create a new GCE instance in mynetwork zone us-central1-a zone

gcloud compute instances create privatenetwork-bastion \
--zone=europe-west1-c --subnet=privatesubnet

gcloud compute instances create privatenetwork-eu-vm \
--zone=europe-west1-a --subnet=privatesubnet



```

