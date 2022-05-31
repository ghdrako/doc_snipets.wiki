One of the most well-known and adopted solutions for microservice networking is Istio. Istio lets you easily
interconnect microservices within a Kubernetes cluster in a sort of overlay network called a service mesh.

Istio has the following features
* **Traffic management**: You can decide how traffic and API calls can be
routed across your service mesh. You can easily implement important
fault-handling properties in your service mesh, such as **circuit
breakers, timeouts, and retries**. Additionally, you can implement
several application deployment testing strategies, such as **A/B testing,
canary**, and so on.
* **Security**: Microservice applications can run anywhere. It is
fundamental to implement a **zero-trust** security approach to ensure safe
communication. Therefore, Istio manages all aspects of security, from
traffic encryption to mutual microservice authentications via digital
certificates and auditing
* **Observability**: Monitoring and logging activities are crucial in modern
applications, especially those built as microservices. Istio generates
service metrics such as latency, error, traffic, and saturation (the **golden
signals**) to monitor application performance. It also generates
distributed traces to monitor call flows within a service mesh. Istio
generates access logs as well for auditing purposes.

To achieve all this, Istio relies on the Envoy proxies that are deployed along
with your application microservices. Indeed, all traffic leaving and entering
your mesh is proxied by the Envoys that are actually implementing your
application data plane networking. On the other hand, the control plane of
your service mesh is implemented by istiod, a daemon running in your
Kubernetes cluster that is responsible for the service mesh governance.
istiod is composed of three elements, Pilot, Citadel, and Galley