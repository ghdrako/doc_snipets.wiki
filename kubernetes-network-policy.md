* https://github.com/ahmetb/kubernetes-network-policy-recipes
* https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
* https://snyk.io/blog/kubernetes-network-policy-best-practices/


The Kubernetes Network Policy API supports the following features:
* Policies are namespace scoped
* Policies are applied to pods using label selectors
* Policy rules can specify the traffic that is allowed to/from pods, namespaces, or CIDRs
* Policy rules can specify protocols (TCP, UDP, SCTP), named ports or port numbers


```
spec:
  podSelector:
    matchLabels:
      app: wordpress
  policyTypes:
    - Egress
    - Ingress
```
The below section allows ingress on ports 443 and 80 from:
* All Pods labeled wordpress
* All public internet traffic (cidr: 0.0.0.0/0)
* All IP addresses within the range 172.16.0.0/16, which might represent a corporate IP range (a VPN, VLAN, or subnet).

```
  ingress:
    - from:
      - podSelector:
          matchLabels:
            app: wordpress
      ports:
        - port: 443
        - port: 80  
    - from:
      - ipBlock:
          cidr: 172.16.0.0/16
      ports:
        - port: 443
        - port: 80
    - from:
      - ipBlock:
          cidr: 0.0.0.0/0
      ports:
        - port: 443
        - port: 80
```
We allow all outgoing traffic communication from Pods labeled webapp on ports 1433 (SQL) and 53 (DNS).

Specifying the webapp label ensures no other Pod can communicate with the SQL Server instances, eliminating all associated security risks. Similarly, the configuration allows port 53 to connect to all Pods in the cluster.

```
egress: 
    - to:
        - namespaceSelector: {}
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - port: 53
          protocol: UDP
    - to:
        - podSelector:
            matchLabels:
              app: wordpress
      ports:
        - port: 3306
```