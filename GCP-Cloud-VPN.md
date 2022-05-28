### Hybrid connectivity
* VPN
* Interconnect
* Peering


Cloud VPN is a **regional service** that will securely connect your on-premises network to
GCP VPC using an IPSec tunnel. All traffic traversing the internet through the tunnel
is encrypted. Both the IKEv1 and IKEv2 ciphers are supported. The VPN connection
requires a Cloud VPN gateway, an on-premises VPN gateway, and two VPN tunnels that
are set up from the perspective of each gateway. A connection is established when both
tunnels are created. The on-premise gateway can be either a hardware or software device.
There is a special requirement that the MTU of your on-premises gateway should not be
higher than 1,460 bytes. VPN supports both static and dynamic routes. Dynamic routes
are managed by the routers in the VPC network and use Border Gateway Protocol
(BGP), while static routes are created manually and support route next hops.

Types of VPN gateways:
* HA VPN
* Classic VPN

### HA VPN
An HA VPN, as you may suspect, is a highly available VPN solution that allows us to
connect our on-premises network to a GCP VPC in a single region. Due to its highly
available nature, an HA VPN offers a 99.99% SLA on service availability. When we create
this type of VPN, GCP automatically creates two external IP addresses – one for each of its
fixed interfaces and each HA VPN gateway interface supports multiple tunnels. We should
note that it is possible to configure an HA VPN with only a single active interface and one
external IP, however this will not offer the SLA mentioned. There are some requirements
that need to be in place to achieve the 99.99% availability SLA.

