---
tags:
  - cloud
  - gcp
---

# GCP Anthos

### GCP Anthos
Daty wsparcia dla wersji ASM
* https://cloud.google.com/service-mesh/docs/supported-features

* https://cloud.google.com/sdk/gcloud/reference/container/hub/memberships/list
```
$  gcloud container hub memberships list
```

#### unregister from anthos
```
$ gcloud container hub memberships unregister  c1-biz-acp-gcp-pr --gke-cluster=europe-west3-a/c1-biz-acp-gcp-pr
Waiting for membership to be deleted...done.
```


#### register
```
gcloud container hub memberships register c1-biz-acp-gcp-pr-biz-acp-gcp-pr-europe-west3-a --project=biz-acp-gcp-pr 
--enable-workload-identity
--gke-uri=https://container.googleapis.com/v1/projects/biz-acp-gcp-pr/zones/europe-west3-a/clusters/c1-biz-acp-gcp-pr
```