```
gcloud compute --project=qwiklabs-gcp-02-db06841a2d61 firewall-rules create "gcloud compute networks subnets list --sort-by=NETWORK" --direction=INGRESS --priority=1000 --network=managementnet --action=ALLOW --rules=tcp:22,tcp:3389 --source-ranges=0.0.0.0/0
```