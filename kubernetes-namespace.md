Kubernetes namespaces


Feature | Benefit
-- | --
Role-based access control (RBAC) per namespace | Enhanced security
Resource isolation, Fewer API operations per namespace in large clusters | Improved performance
Resource quotas per namespace | Better capacity management
Name scoping provided by namespace | Efficient organization

Namespace important concepts:
* Resources inside namespaces are logically separated from each other but they can still communicate
* Namespaces dont provide true multi-tenancy the way other solutions do ( such as public cloud virtual infrastructure or Openstack Private Cloud )
* There is a single default Kubernetes namespace, but you can create as many namespaces as needed within a cluster
* Namespaces cannot be nested within each other.
