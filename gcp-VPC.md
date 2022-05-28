VPC - Virtual Private Cloud

VPS is global resource and vpc subnet is regional resource
vpc subnets in different region to connect not reqiure vpn gatway. Is not need vpn to traffic between regions.

Quota - 5 vpc per project

* VPN
* Cloud Router
* Firewall
* NAT
* Subnets
* IP Ranges
* VPC Peering
* Cloud Interconnect
* Flow Logs  - enable logging of the actual flows from your VMs
* Private Google Access 
* Shared VPC

### Flow logs
VPC Flow Logs records a sample of network flows sent from and received by VM instances, including instances used as GKE nodes. These logs can be used for network monitoring, forensics, real-time security analysis, and expense optimization.

### Private Google Access
VM instances that only have internal IP addresses (no external IP addresses) can use Private Google Access. They can reach the external IP addresses of Google APIs and services. The source IP address of the packet can be the primary internal IP address of the network interface or an address in an alias IP range that is assigned to the interface. If you disable Private Google Access, the VM instances can no longer reach Google APIs and services; they can only send traffic within the VPC network.

Private Google access is enabled on a subnet by subnet basis and supports most Google cloud services except for App Engine Memcache, Filestore, and Memorystore.

Once you enable private Google access for subnet on that VPC network, Google cloud will allow any virtual machines that are attached to that subnet to send traffic to the external IP addresses of Google APIs and services. 

More specifically, traffic to Google APIs and services is allowed from the primary internal IP address of a virtual machine’s network interface, as long as it’s attached to a subnet enabled for private google access AND as long as it doesn’t have an external IP address assigned to it. Traffic to Google APIs and services is also allowed from an internal IP address that is part of an alias IP range of a virtual machine’s network interface that’s attached to a subnet that’s been enabled for private google access.

enabling private Google access doesn’t automatically enable any APIs. The APIs that you want to use need to be separately enabled through the APIs and services page in the Google cloud console.

### Dynamic routing mode
The dynamic routing mode of a VPC network—either regional or global— determines which subnet routes the Cloud Routers in that network advertise.

### Shared VPC
When you use Shared VPC, you designate a project as a **host project** and attach one or more other service projects to it. The VPC networks in the host project are called **Shared VPC networks**. [Eligible resources](https://cloud.google.com/vpc/docs/shared-vpc#resources_that_can_be_attached_to_shared_vpc_networks_from_a_service_project) from service projects can use subnets in the Shared VPC network.