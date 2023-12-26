* Extension OpeShift to istio https://maistra.io/docs/ossm-vs-community.html



![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/924d1b0d-0bf0-4c84-944f-d26ab88a98c9)


The Istio Service Mesh comprises a data plane and a control plane.

* **Istio control plane** will be installed on its own separate set of nodes. The control plane comprisesnistiod components as well as a few other Kubernetes configs, which, altogether, are responsible for managing and providing service discovery to the data plane, propagation of configuration related to security and traffic management, as well as providing and managing identity and certificates to data plane components.
* **The data plane** is another part of the Service Mesh that consists of Istio proxies deployed alongside the application container in the Pod. Istio proxies are basically Envoy. Envoy is an application-aware service proxy that mediates all network traffic between microservices, based on instructions from the control plane. Envoy also collects various metrics and reports back telemetry to various add-on tools.



Gateway is generally used to expose a VirtualService to the outside world. So with this object we can control how and which traffic from outside will reach one of our VirtualServices. It is also possible to specify how Gateway treats the traffic, E.g. [TLS termination](https://istio.io/latest/docs/tasks/traffic-management/ingress/secure-ingress/) or [SNI passthrough](https://istio.io/latest/docs/tasks/traffic-management/ingress/ingress-sni-passthrough/).

In short Gateway is for external traffic while VirtualService is for traffic that is already inside the istio cluster.

Destination rules are applied after virtual service routing rules are evaluated, so they apply to the traffic's “real” destination. In particular, you use destination rules to specify named service subsets, such as grouping all a given service's instances by version.




### Istio Gateway

_Ingress_ refers to traffic that originates outside the network
and is intended for an endpoint within the network. The traffic is first routed to an
_ingress point_ that acts as a gatekeeper for traffic coming into the network.
Hosting multiple different services at a single entry point is known as _virtual hosting_

_virtual IP address_ that represents our service and forwards traffic to our actual service instances,
provides us with higher-availability and flexibility. The virtual IP is bound to a
type of _ingress point_ known as a _reverse proxy_. The reverse proxy is an intermediary component 
that’s responsible for distributing requests to backend services and does not correspond to any specific service. 
The reverse proxy can also provide capabilities like load balancing so requests don’t overwhelm any one backend.


Istio uses a single Envoy proxy as the _ingress gateway_.
The _Gateway_ resource defines ports, protocols, and _virtual hosts_
that we wish to listen for at the edge of our service-mesh cluster. `VirtualService`
resources define where traffic should go once it’s allowed in at the edge.
Istio Gateway handles the L4 and L5 concerns, while VirtualService handles the L7 concerns. 


For production, you should run the ingress gateway component in its own
namespace, separate from istio-system. In (Istio 1.13.0), the secret used for TLS in the gateway can only be retrieved if it’s in
the same namespace as the Istio ingress gateway. 


**Istio’s gateway is really just a simple Envoy proxy that’s not deployed as a sidecar.** This means you
can use the gateway for various use cases such as ingress (covered here), egress,
shared-gateway functionality, multi-cluster proxying, and so on.

TLS mode is configurable per host with one of the following modes:
* **Encrypt** and prevent man-in-the-middle attacks with the ``SIMPLE`` TLS mode.
* **Mutually** authenticate both server and client with the ``MUTUAL`` TLS mode.
* Admit and reverse proxy encrypted traffic using the **SNI** header with the ``PASSTHROUGH`` TLS mode.


```
kubectl -n istio-system exec \
deploy/istio-ingressgateway -- ps
```
Two Istio resources: Gateway and VirtualService are fundamental for getting traffic to flow in Istio.

```
kubectl get svc istio-ingressgateway -n istio-system
$ export INGRESS_HOST=$(kubectl -n istio-system get service istio-ingressgateway -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
$ export INGRESS_PORT=$(kubectl -n istio-system get service istio-ingressgateway -o jsonpath='{.spec.ports[?(@.name=="http2")].port}')
$ export SECURE_INGRESS_PORT=$(kubectl -n istio-system get service istio-ingressgateway -o jsonpath='{.spec.ports[?(@.name=="https")].port}')
$ export TCP_INGRESS_PORT=$(kubectl -n istio-system get service istio-ingressgateway -o jsonpath='{.spec.ports[?(@.name=="tcp")].port}')
```

### Configuring ingress using an Istio gateway
1. Create an Istio Gateway
To configure an ingress gateway in Istio, we use the Gateway resource and specify which ports we wish to open and what virtual hosts to allow for those ports.

```
$ kubectl apply -f - <<EOF
apiVersion: networking.istio.io/v1alpha3
kind: Gateway
metadata:
  name: httpbin-gateway     # Name of the gateway
spec:
  selector:
    istio: ingressgateway # use Istio default gateway implementation
  servers:
  - port:
      number: 80   # Ports to expose
      name: http
      protocol: HTTP
    hosts:
    - "httpbin.example.com"  # Host(s) for this port
EOF
```
We exposes an HTTP port on port 80 that accepts traffic destined for virtual host httpbin.example.com

Our Gateway resource configures Envoy to listen on port 80 and expect HTTP traffic.

```
istioctl -n istio-system proxy-config \
listener deploy/istio-ingressgateway


istioctl proxy-config route deploy/istio-ingressgateway \
-o json --name http.8080  -n istio-system
```

The Pod running the gateway, whether that’s the default istio-ingressgateway or your own custom gateway, must be able to listen on a port or IP that is exposed outside the cluster. If you’re deploying on a cloud service like Google Container Engine (GKE), make sure you use a service of type LoadBalancer, which gets an externally routable IP address. 


2. Configure routes for traffic entering via the Gateway:
So far, all we’ve done is configure an Istio gateway to expose a specific port, expect a specific protocol on that port, and define specific hosts to serve from the port/protocol pair. When traffic comes into the gateway, we need a way to get it to a specific service within the service mesh; and to do that, we’ll use the `VirtualService` resource. In Istio, a `VirtualService` resource defines how a client talks to a specific service through its fully qualified domain name, which versions of a service are available, and other routing properties (like retries and request timeouts).



```
$ kubectl apply -f - <<EOF
apiVersion: networking.istio.io/v1alpha3
kind: VirtualService
metadata:
  name: httpbin    # Name of the virtual service 
spec:
  hosts:
  - "httpbin.example.com"   # Virtual host name(s) to match
  gateways:
  - httpbin-gateway         # Gateways to which this applies
  http:
  - match:
    - uri:
        prefix: /status
    - uri:
        prefix: /delay
    route:
    - destination:         # Destination service for this traffic
        port:
          number: 8000
        host: httpbin
EOF
```
```
$ curl -s -I -HHost:httpbin.example.com "http://$INGRESS_HOST:$INGRESS_PORT/status/200"
```

Wo work in browser change ``` - "httpbin.example.com" ``` to ```  - "*" ```

```
istioctl proxy-config route deploy/istio-ingressgateway \
-o json --name http.8080  -n istio-system
```

The `Gateway` resource defines ports, protocols, and `virtual hosts` that we wish to listen for at the edge of our service-mesh cluster. `VirtualService` resources define where traffic should go once it’s allowed in at the edge.







#### extensionProviders 
extensionProviders | ExtensionProvider[] | Defines a list of extension providers that extend Istio’s functionality. For example, the AuthorizationPolicy can be used with an extension provider to delegate the authorization decision to a custom authorization system.
extensionProviders	[ExtensionProvider[]](https://istio.io/latest/docs/reference/config/istio.mesh.v1alpha1/#MeshConfig-ExtensionProvider)	
Defines a list of extension providers that extend Istio’s functionality. For example, the AuthorizationPolicy can be used with an extension provider to delegate the authorization decision to a custom authorization system.


#### Parameters
https://istio.io/latest/docs/reference/config/istio.mesh.v1alpha1/


holdApplicationUntilProxyStarts | BoolValue | Boolean flag for enabling/disabling the holdApplicationUntilProxyStarts behavior. This feature adds hooks to delay application startup until the pod proxy is ready to accept traffic, mitigating some startup race conditions. Default value is ‘false’.


``spec.meshConfig.defaultConfig.holdApplicationUntilProxyStarts`` is used as default setting
```
apiVersion: install.istio.io/v1alpha2
kind: IstioOperator
spec:
  meshConfig:
    defaultConfig:
      holdApplicationUntilProxyStarts: true
```
Pod annotation can override that.

annotations:
  proxy.istio.io/config: '{ "holdApplicationUntilProxyStarts": false }'

```
spec:
…
  template:
    metadata:
…
      annotations:
        proxy.istio.io/config: '{"holdApplicationUntilProxyStarts": true }'

```