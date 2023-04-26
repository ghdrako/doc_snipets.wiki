* https://github.com/ahmetb/kubernetes-network-policy-recipes
* https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
* https://snyk.io/blog/kubernetes-network-policy-best-practices/


The Kubernetes Network Policy API supports the following features:
* Policies are namespace scoped
* Policies are applied to pods using label selectors
* Policy rules can specify the traffic that is allowed to/from pods, namespaces, or CIDRs
* Policy rules can specify protocols (TCP, UDP, SCTP), named ports or port numbers