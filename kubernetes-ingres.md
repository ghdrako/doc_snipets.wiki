* https://devopscube.com/setup-prometheus-monitoring-on-kubernetes/

Ingress is a native Kubernetes resource like pods, deployments, etc. Using ingress, you can maintain the DNS routing configurations. The ingress controller does the actual routing by reading the routing rules from ingress objects stored in etcd.

Without Kubernetes ingress, to expose an application to the outside world, you will add a service Type Loadbalancer to the deployments.

ingress add a reverse proxy layer (Ingress controller implementation) between the load balancer and the kubernetes service endpoint. 

Note: The AWS, GCP cloud ingress controller implementation differs a little. The loadbalancer itself acts as a ingress controller. Refer to the [GKE ingress setup](https://devopscube.com/setup-ingress-gke-ingress-controller/) blog to understand more.

Key things to understand about ingress objects.
1. An **ingress object** requires an ingress controller for routing traffic.
2. And most importantly, the external traffic does not hit the ingress API, instead, it will hit the **ingress controller** service endpoint configured directly with a load balancer.

### Kubernetes Ingress Controller

Ingress controller is not a native Kubernetes implementation. This means It doesn’t come default in the cluster.

We need to set up an ingress controller for the ingress rules to work. There are several open-source and enterprise ingress controllers available.

An ingress controller is typically a reverse web proxy server implementation in the cluster. In kubernetes terms, it is a reverse proxy server deployed as [kubernetes deployment](https://devopscube.com/kubernetes-deployment-tutorial/) exposed to a service type Loadbalancer.

You can have multiple ingress controllers in a cluster mapped to multiple load balancers. Each ingress controller should have a unique identifier named ingress-class added to the annotation.