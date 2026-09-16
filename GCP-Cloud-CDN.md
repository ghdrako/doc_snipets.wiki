---
tags:
  - cloud
  - gcp
---

# GCP Cloud CDN

Through Google's global edge network, Cloud CDN can accelerate
websites and applications and improve the user experience. **Cloud CDN
requires an HTTP(S) load balancer that provides the frontend IP address
that receives users' requests and forwards them to the backends**. In GCP,
there are distinct types of backends that can work with Cloud CDN:
Managed instance groups: 
* **Groups of Compute Engine instances** running on a region with autoscaling
* **Zonal Network Endpoint Groups (NEGs)**: A group of IP addresses of
running virtual machines or containers in one specific zone or a group
of IP addresses and ports of running services
* **Serverless NEGs**: A group of serverless services such as Cloud Run,
Cloud Functions, or App Engine sharing the same URL
* **Internet NEGs**: A group of IP addresses running outside GCP
Cloud storage bucket: GCP object storage that's used to store any type
of file at scale


All these backend types are called origin servers when we consider the
Cloud CDN architecture.