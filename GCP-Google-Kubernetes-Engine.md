GKE is a management platform based on an open source orchestration protocol of the
same name (Kubernetes) that essentially groups together your containers for easier
discovery, tracking, debugging, and overall management.

Kubernetes (the open source system) facilitates development by automating many aspects
of container-based software development such as deployment, scaling, and how containers
talk to each other.

you might also be interested in GKE if you're planning
on running your application in multiple environments such as in separate development,
testing, and production environments or on multi-cloud or hybrid cloud environments,
and so on. Multiple environments also help if you want to run different instances in
different geographical regions (due to language, legal, and political barriers, and other
factors).

GKE is also one of the better options if you want to have continuous
integration/continuous deployment (CI/CD) pipelines in your development. Finally,
GKE supports network protocols other than HTTP/S, something not available in GAE or
Cloud Functions.

Similar to Cloud Run, GKE is based around containers, and if your application isn't
containerized, using GKE is out of the question. Also, GKE isn't the most cost-effective
compute option available, although it is quite economical if your application has high
utilization—that is, it can use all of the resources provisioned to your VMs


```
gcloud container clusters create bootcamp --num-nodes 5 --scopes "https://www.googleapis.com/auth/projecthosting,storage-rw"
```
