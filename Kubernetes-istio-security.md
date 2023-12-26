When deployed in Kubernetes, Istio relies on Kubernetes service accounts to identify the roles of workloads in a Service Mesh. The Istio CA watches the Kubernetes API server for the addition/deletion/modification of any service accounts in the namespace with Istio injection enabled. It creates a key and certificates for each service account and, during Pod creation,
the certificate and key are mounted onto the sidecar. The Istio CA is responsible for managing the life
cycle of the certificates distributed to the sidecars, including the rotation and management of private
keys. Using the Secure Production Identity Framework for Everyone (SPIFFE) format identities,
Istio provides a strong identity to each service along with service naming, which represents the role
that can be taken up by the identity assigned to the service.

SPIFFE is a set of open source standards for software identity. SPIFFE provides platform-agnostic
interoperable software identities along with interfaces and documents required to obtain and validate
cryptographic identity in a fully automated fashion.

In Istio, each workload is automatically assigned an identity represented in the X.509 certificate format.
The creation and signing of certificate signing request (CSRs) are managed by the Istio control plane


```
$ istioctl proxy-config all po/envoydummy-2-7488b58cd7-m5vpv -n 
utilities -o json | jq -r '.. |."secret"?' | jq -r 'select(. 
name == "default")' | jq -r '.tls_certificate.certificate_ 
chain.inline_bytes' | base64 -d - | step certificate
inspect --short
```

##### step CLI
You will need to install step CLI to be able to run the preceding command. To install it, please follow the documentation at https://smallstep.com/docs/step-cli.

In the output of the preceding command, you will notice that the Subject Alternative Name (SAN)
is spiffe://cluster.local/ns/utilities/sa/default. This is the SPIFFE ID, which
functions as the unique name:
* spifee is the URI scheme
* cluster.local is the trust domain
* /ns/utilities/sa/default is the URI identifying the service account associated with the workload:
* ns stands for namespace
* sa stands for service account
```
$ kubectl get po/envoydummy-2-7488b58cd7-m5vpv -n utilities -o json | jq .spec.serviceAccountName
"default"
```
The value default for service accounts comes from the service account attached to the workload.If we didn’t associate any service accounts then by default, Kubernetes associated the default service account.  Kubernetes creates a service account named default in every namespace:
```
% kubectl get sa -n utilities
```

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/6c4e5be2-aab3-474e-9683-e90e431c1539)

These are the key concepts to remember:
* The Istio CA manages keys and certificates and the SANs in certificates are in SPIFFE format
* Istiod distributes authentication and authorization security policies to all sidecars in the mesh
* Sidecars enforce authentication and authorization as per security policies distributed by Istiod

### Authentication using mutual TLS

#### Service-to-service authentication
Istio provides service-to-service authentication by using mTLS for transport authentication. During traffic processing, Istio performs the following:
* All outbound traffic from Pods is rerouted to istio-proxy.
* istio-proxy starts an mTLS handshake with the server-side istio-proxy. During the handshake, it also does a secure naming check to verify that the service account presented in the server certificate can run the Pod.
* The server-side istio-proxy verifies the client-side istio-proxy in the same fashion and if all is okay, a secure channel is established between the two proxies.

Istio provides the following two options when implementing mTLS:
* **Permissive mode**: In permissive mode, Istio allows traffic in both mTLS and non-mTLS mode. This feature is primarily to improve the onboarding of clients to mTLS. Clients who are not yet ready to communicate over mTLS can continue communicating over TLS with the view that they will eventually migrate to mTLS whenever they are ready.
• **Strict mode**: In strict mode, Istio enforces strict mTLS and any non-mTLS traffic is not allowed.



* The ``PeerAuthentication`` resource configures the proxy to authenticate service-to-service traffic. On successful authentication, the proxy extracts the information encoded in the peer’s certificate and makes it available to authorize the request.\
* The ``RequestAuthentication`` resource configures the proxy to authenticate end-user credentials against the servers that issued them. On successful authentication, it also extracts the information encoded in the credential and makes it available for authorizing the request.
* The ``AuthorizationPolicy`` resource configures the proxy to authorize or reject requests by making decisions based on the data extracted by the previous two
resources.
###  PeerAuthentication
```
apiVersion: "security.istio.io/v1beta1"
kind: "PeerAuthentication"
metadata:
  name: "default"
  namespace: "istio-system"
  spec:
    mtls:
      mode: STRICT

```
we can prohibit clear-text traffic by creating a mesh-wide policy that enforces the `STRICT` mutually authentication mode. A mesh wide `PeerAuthentication` policy must fulfill two conditions: it must be applied in the Istio installation namespace, and it must be named "default". 

NOTE
Naming mesh-wide resources "default" is not a requirement but rather a convention so that only one mesh-wide `PeerAuthentication` resource is created.


* https://itnext.io/setting-up-ssl-certificates-with-istio-gateway-a3ac16043ea6
* https://itnext.io/setting-up-ssl-certificates-with-istio-gateway-a3ac16043ea6
* https://istio.io/latest/docs/tasks/security/authorization/authz-jwt/
