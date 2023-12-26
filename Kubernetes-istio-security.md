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
