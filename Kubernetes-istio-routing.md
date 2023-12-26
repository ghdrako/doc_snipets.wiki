### Prerequisites for Istio routing

#### Naming Service Ports
Istio routing requires names for ports that are defined in the Kubernetes
services in the `<protocol>[<-suffix>]` format. The following are the
Istio-supported protocols:
* http
* http2
* https
* grpc
* mysql
* mongo
* redis
* tcp
* tls
* udp

Different services can have the same name for their
ports, but the same service can’t have identical names for different ports . It
is important to note that this is a naming convention followed by Istio and
does not add any additional protocol values to the Kubernetes specification.

#### Pods with Version Labels
Istio will do routing based on application versions. To select nodes of a
version, they must be labeled accordingly. Thus, all our deployments and
pods must have app and version labels applied. Istio also uses these labels
in metrics and telemetry data collection. 


#### Declared Pod Ports
Istio routing can be applied only if the port exposed by the pod is declared
in the deployment template. Ports can be declared as a list for the
`containerPort` field in the deployment template. According to the
Kubernetes documentation, the `containerPort` field is for information
purposes. A container can run a service listening on 0.0.0.0 and a port. This
port will be accessible from all containers in the cluster. Istio routing will be
bypassed if it is applicable to ports that are not part of the deployment
template.


### Configuring Istio routing
Request routing is configured in a service mesh using the `VirtualService` and `DestinationRule` components.
![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/3f960aac-3f28-480b-a8b2-5a7cbb6a8d83)
