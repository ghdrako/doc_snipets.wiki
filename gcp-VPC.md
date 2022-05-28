VPC - Virtual Private Cloud

VPS is global resource and vpc subnet is regional resource
vpc subnets in different region to connect not reqiure vpn gatway. Is not need vpn to traffic between regions.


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

### Private Google Access
VM instances that only have internal IP addresses (no external IP addresses) can use Private Google Access. They can reach the external IP addresses of Google APIs and services. The source IP address of the packet can be the primary internal IP address of the network interface or an address in an alias IP range that is assigned to the interface. If you disable Private Google Access, the VM instances can no longer reach Google APIs and services; they can only send traffic within the VPC network.
