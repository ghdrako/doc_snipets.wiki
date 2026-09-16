---
tags:
  - cloud
  - gcp
  - networking
---

# GCP vcp network

```
gcloud compute networks create privatenet --subnet-mode=custom
```
```
gcloud compute networks subnets create privatesubnet-us --network=privatenet --region=us-central1 --range=172.16.0.0/24
```
```
gcloud compute networks subnets create privatesubnet-eu --network=privatenet --region=europe-west4 --range=172.20.0.0/20
```
```
gcloud compute networks list
gcloud compute networks subnets list --sort-by=NETWORK
```
```
gcloud compute --project=qwiklabs-gcp-02-db06841a2d61 firewall-rules create managementnet-allow-icmp-ssh-rdp --direction=INGRESS --priority=1000 --network=managementnet --action=ALLOW --rules=tcp:22,tcp:3389 --source-ranges=0.0.0.0/0
```

```
gcloud compute firewall-rules create privatenet-allow-icmp-ssh-rdp --direction=INGRESS --priority=1000 --network=privatenet --action=ALLOW --rules=icmp,tcp:22,tcp:3389 --source-ranges=0.0.0.0/0
```