---
tags:
  - networking
  - sysadmin
---

# Network ipconfig ifconfig

#### ipconfig
clears the DNS cache on your computer, which can help resolve issues with website access by forcing your system to retrieve fresh DNS information
```
ipconfig /flushdns
```
#### ifconfig

The status of all active network interfaces can be seen using the following command:-
```
 $ ifconfig
```
For listing all interfaces currently available, whether up or down, use the -a flag. like this:
```
$ ifconfig -a  
```
Condense information about network interface
```
$ ifconfig -s
```
For assigning an IP address to an interface, run the following command:
```
$ sudo ifconfig eth0 195.167.54.6 netmask 255.255.255.0
```
For activating a network interface, use the following command:
```
$ sudo ifconfig up eth0
```
For deactivating or shutting down a network interface, run the following command:
```
$ sudo ifconfig down eth0
```
