### Load balancer types
* HTTP(S) load balancing (external(Global) and internal(Regional))
* SSL proxy load balancing(Global)
* TCP proxy load balancing(Global)
* Network load balancing (Regional)
* Internal TCP/UDP load balancing (Regional)

In the case of a proxy, the source IP is swapped to the proxy's IP as the connection is terminated at the proxy. 
In the case of a load balancer,the source IP is preserved. 
Keep this in mind when you configure your firewall rules using the source IP.