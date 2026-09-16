---
tags:
  - proxy
---

# Proxy

* https://github.com/flipt-io/reverst


A proxy server is an intermediary piece of hardware/software sitting between the client and the backend server. It receives requests from clients and relays them to the origin servers. Typically, proxies are used to filter requests, log requests, or sometimes transform requests (by adding/removing headers, encrypting/decrypting, or compression).

There are two types of proxies:
* Forward Proxy
* Reverse proxy

A traditional forward proxy server allows multiple clients to route traffic to an external network. For instance, a business may have a proxy that routes and filters employee traffic to the public Internet. A reverse proxy, on the other hand, routes traffic on behalf of multiple servers


#### Forward Proxy

A forward proxy, often called a proxy, proxy server, or web proxy is a server that sits in front of a group of client machines. When those computers make requests to sites and services on the internet, the proxy server intercepts those requests and then communicates with web servers on behalf of those clients, like a middleman.       
```
                                                    --> server 1
client group ----> forward proxy ---> internet ----|--> server 2 
                                                    --> server 3
```
Advantages
* Block access to certain content
* Allows access to [geo-restricted](https://en.wikipedia.org/wiki/Geo-blocking) content
* Provides anonymity
* Avoid other browsing restrictions   

### Reverse Proxy

A reverse proxy is a server that sits in front of one or more web servers, intercepting requests from clients. When clients send requests to the origin server of a website, those requests are intercepted by the reverse proxy server.
```
                                                    --> server 1
client group ---->  internet ---> forward proxy ---|--> server 2 
                                                    --> server 3
```
The difference between a forward and reverse proxy is subtle but important. A simplified way to sum it up would be to say that a forward proxy sits in front of a client and ensures that no origin server ever communicates directly with that specific client. On the other hand, a reverse proxy sits in front of an origin server and ensures that no client ever communicates directly with that origin server.  

Advantages
* Improved security
* Caching
* SSL encryption
* Load balancing
* Scalability and flexibility

Example:
* [Nginx](https://www.nginx.com/)
* [HAProxy](http://www.haproxy.org/)
* [Traefik](https://doc.traefik.io/traefik)
* [Envoy](https://www.envoyproxy.io/)


* Envoy/Linkerd for service mesh
* Nginx/HAProxy for edge proxy
* ATS for caching proxy
* HAProxy shines in load balancing among different database instances 
           
* https://www.haskellforall.com/2024/08/firewall-rules-not-as-secure-as-you.html
* https://www.haskellforall.com/2021/09/forward-and-reverse-proxies-explained.html
Bypassing firewall posibilities
* [forward proxies](https://en.wikipedia.org/wiki/Proxy_server) (e.g. squid)
* [TLS-terminating reverse proxies](https://en.wikipedia.org/wiki/TLS_termination_proxy) (e.g. nginx or stunnel)
* [reverse tunnels](https://en.wikipedia.org/wiki/Reverse_connection) (e.g. ssh -R)
* [corkscrew](https://github.com/bryanpkc/corkscrew)

#### Forward proxy 

Wydostanie sie na zewnatrz - Outbound connection

A forward proxy is a proxy that lets the client decide which upstream host to connect to. In our case, the “client” is the internal host that resides in the customer datacenter that is trying to bypass the firewall.

For example, suppose that your external host’s address is external.example.com and your internal hosts’s address is internal.example.com. Your customer might have a firewall rule that prevents internal.example.com from connecting to any host other than external.example.com. 

To bypass this rule ,host a forward proxy at external.example.com and then any time internal.example.com wants to connect to any other domain (e.g. google.com) it can just route the request through the forward proxy hosted at external.example.com. For example, squid is one example of a forward proxy that you can use for this purpose, and you could configure it like this:
```
acl internal src ${SUBNET OF YOUR INTERNAL SERVER(S)}

http_access allow internal
http_access deny all
```
… and then squid will let any program on internal.example.com connect to any host reachable from external.example.com so long as the program configured http://external.example.com:3128 as the forward proxy. For example, you’d be able to run this command on internal.example.com:
```
$ curl --proxy http://external.example.com:3128 https://google.com
```
… and the request would succeed despite the firewall because from the customer’s point of view they can’t tell that you’re using a forward proxy.

The connection to squid **isn’t encrypted **(note that the scheme for our forward proxy URI is http and not https). So we want to encrypt the traffic to the proxy! There are quite a few ways to do this, but the most common approach is to put a “TLS-terminating reverse proxy” in front of any service that needs to be encrypted.

A reverse proxy is a proxy where the proxy decides which upstream host to connect to (instead of the client deciding). A TLS-terminating reverse proxy is one whose sole purpose is to provide an encrypted endpoint that clients can connect to and then it forwards unencrypted traffic to some (fixed) upstream endpoint (e.g. squid running on external.example.com:3128 in this example).

There are quite a few services created for doing this sort of thing, but the three I’ve personally used the most throughout my career are:

   * nginx
   * haproxy
   * stunnel

You would run stunnel on external.example.com with a configuration that would look something like this:

[default]
accept = 443
connect = localhost:3128
cert = /path/to/your-certificate.pem

… and now connections to https://external.example.com are encrypted and handled by stunnel, which will decrypt the traffic and route those requests to squid running on port 3128 of the same machine.




#### Reverse proxy
* https://startwithawhy.com/reverseproxy/2024/01/15/ReverseProxy-Deep-Dive.html
* https://habr.com/ru/companies/yandex/articles/858662/
* https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf
* https://github.com/kndrvt/mhs


Dostanie sie do srodka z zewnatrz - inbound connections

reverse tunnel which lets you tunnel inbound connections over outbound connections. Most reverse tunnels exploit two properties of TCP connections:

* TCP connections may be long-lived (sometimes very long-lived)
* TCP connections must necessarily support network traffic in both directions

create an SSH reverse tunnel by running a command like this from the internal machine (e.g. internal.example.com):
```
$ ssh -R "${EXTERNAL_PORT}:localhost:${INTERNAL_PORT}" -N external.example.com
```
In an SSH reverse tunnel, the internal machine (e.g. internal.example.com) initiates an outbound TCP request to the SSH daemon (sshd) listening on the external machine (e.g. external.example.com). When sshd receives this TCP request it keeps the TCP connection alive and then listens for inbound requests on EXTERNAL_PORT of the external machine. sshd forward all requests received on that port through the still-alive TCP connection back to the INTERNAL_PORT on the internal machine. This works fine because TCP connections permit arbitrary data flow both ways and the protocol does not care if the usual request/response flow is suddenly reversed.

From the point of view of the customer’s firewall, our internal machine has just made a single long-lived outbound connection to external.example.com and they cannot easily tell that the real requests are coming in the other direction (inbound) because those requests are being tunneled inside of the outbound request.

##### Problems:
* A customer’s firewall can notice (and ban) a long-lived connection
* A customer’s firewall will notice that you’re making an SSH connection of some sort

Even when the SSH connection is encrypted it is still possible for a firewall to detect that the SSH protocol is being used. A lot of firewalls will be configured to ban SSH traffic by default unless explicitly approved.

##### Solution:
corkscrew is an extremely simple tool that wraps an SSH connection in an HTTP connection. This lets us disguise SSH traffic as HTTP traffic (which we can then further disguise as HTTPS traffic by encrypting the connection using stunnel).

Normally, the only thing we’d need to do is to extend our ssh -R command to add this option:

ssh -R -o 'ProxyCommand /path/to/corkscrew external.example.com 443 %h %p` …

… but this doesn’t work because corkscrew doesn’t support HTTPS connections (it’s an extremely simple program written in just a couple hundred lines of C code). So in order to work around that we’re going to use stunnel again, but this time we’re going to run stunnel in “client mode” on internal.example.com so that it can handle the HTTPS logic on behalf of corkscrew.
```
[default]
client = yes
accept = 3128
connect = external.example.com:443
```
… and then the correct ssh command is:
```
$ ssh -R -o 'ProxyCommand /path/to/corkscrew localhost 3128 %h %p` …
```
… and now you are able to disguise an outbound SSH request as an outbound HTTPS request.

MOREOVER, you can use that disguised outbound SSH request to create an SSH reverse tunnel which you can use to forward inbound traffic from external.example.com to any INTERNAL_PORT on internal.example.com. Can you guess what INTERNAL_PORT we’re going to pick?

That’s right, we’re going to forward inbound traffic to port 22: sshd. Also, we’re going to arbitrarily set EXTERNAL_PORT to 17705:
```
$ ssh -R 17705:localhost:22 -N external.example.com
```
Now, (separately from the above command) we can ssh into our internal server via our external server like this:
```
$ ssh -p 17705 external.example.com
```
… and we have complete command-line access to our internal server and the customer is none the wiser.

From the customer’s perspective, we just ask them for an innocent-seeming firewall rule permitting outbound HTTPS traffic from internal.example.com to external.example.com. That is the most innocuous firewall change we can possibly request (short of not opening the firewall at all).


