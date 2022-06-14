Master node:
* **API server**: Exposes the Kubernetes API. It is the frontend of the control plane. In example kubectl transform commands to API request to kube apiserver and convert respons to kubectl response
* **Controller manager**: Multiple controllers are responsible for the overall health of the cluster. in Example Deployment Controler maintain the pods desire state within a cluster.
* **etcd**: A database that hosts the cluster state information.
* **Scheduler**: Responsible for placing the Pods across the nodes to balance resource consumption
Worker node:
* **kubelet**: This reads the Pod specification and makes sure that the right containers run in the Pods. It interacts directly with the master node.
* **kube-proxy**: This is a network proxy running on each node. It enables the usage
of services (we will learn about services shortly).
* **Container runtime**: This is responsible for running containers.

Kubernetes objects:
* Pods
* ReplicaSets
* Replication controllers
* Deployments
* Namespaces

Types of services
* ClusterIP
* NodePort
* LoadBalancer
* ExternalName

Object 
* name - All objects are identified by name - must be unique in kubernetes namespace
* uid - All objects are assigned a unique identifier (UID) by Kubernetes - unique in through all life of cluster
* labels - help identify,organise objects or subset of objects in example 
```
...
  labels:
    app: nginx
    env: test 
    stack: frontend
...

kubectl get pods --selector=app=nginx

```
### Pod
Pods are ephemeral

Pod phases:
* **Pending** - when images are being pulled from the repository, the pod will be in the pending phase.
* **Running** - container are creating
* **Succeeded** - terminate sucesfull and not be restarted
* **Failed** - container terminated with fail
* **Unknown** - pod canno't be retrive - example comunication error between master and kubelet
* **CrashLoopBackOff** - means that one of the containers in the pod exited unexpectedly, even after it was restarted at least once. Usually, CrashLoopBackOff means that the pod isn't configured correctly. 
* **ImagePullBackOff** - problem with download image. The image or tag doesn’t exist or repository required authentication. 

Constainer state in the Pod:
* waiting
* running
* terminating



```
apiVersion: apps/v1
kind: Pod
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  containers:
  - name: nginx
    image: nginx:latest
  ports:
  - containerPort: 80
```
#### Assigning Pods to Nodes
Use any of the following methods to choose where Kubernetes schedules specific Pods:
* [nodeSelector](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#nodeselector) field matching against 
* [node labels](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#built-in-node-labels)
* [Affinity and anti-affinity](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#affinity-and-anti-affinity)
* [nodeName](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#nodename) field


#### Pod disruption budgets
As an application owner, you can create a PodDisruptionBudget (PDB) for each application. A PDB limits the number of Pods of a replicated application that are down simultaneously from voluntary disruptions. For example, a quorum-based application would like to ensure that the number of replicas running is never brought below the number needed for a quorum. A web front end might want to ensure that the number of replicas serving load never falls below a certain percentage of the total.

#### [DNS](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/)
In general a Pod has the following DNS resolution:
```
pod-ip-address.my-namespace.pod.cluster-domain.example.
```
For example, if a Pod in the default namespace has the IP address 172.17.0.3, and the domain name for your cluster is cluster.local, then the Pod has a DNS name:
```
172-17-0-3.default.pod.cluster.local.
```
Any Pods exposed by a Service have the following DNS resolution available:
```
pod-ip-address.service-name.my-namespace.svc.cluster-domain.example.
```
Kazdy pod ma skonfigurowanego DNS-a w oparciu o resolv.conf
```
/etc/resolve.conf
```

Pody maja przypisany adres DNS - adres IP oddzielony myslnikami
```
curl http://<ip oddzielone ->.<namespace>.<usluga np pod svg>.<nazwa klastra>
curl http://10-1-1-19.default.pod.cluster.local:8888

```

### Controler objects types
* Deployment
* StatefulSet
* DeamonSet
* Job



### Deployment
* Roll out updates to the Pods  - in old replica set close pods and in new open newer
* Roll back Pods to the previous revision
* Scale or autoscale Pods
* well-suited for stateless application 
* States
  * progressing states
  * complete state
  * failed state
 
```
apiVersion: apps/v1
kind: Deployment
metadata:
name: nginx-deployment
labels:
app: nginx
spec:
replicas: 3
selector:
matchLabels:
app: nginx
template:
metadata:
labels:
app: nginx
spec:
containers:
- name: nginx
image: nginx:1.7.9
ports:
- containerPort: 80
```

### Namespace
Namespaces provides scope for naming resources such as pods,deployments, and controllers.
Namespaces also let you implement resource quotas across the cluster. These quotas define limits for
resource consumption within a namespace.

There are three initial namespaces in a cluster.
* default -  The first is a default namespace for objects with no other namespace defined.
* system -  kube system name space for objects created by the Kubernete system itself. When you use the kubectl command, by default,items in the kube system namespace are excluded, but you can choose to view its contents explicitly.
* kube-public - for objects that are publicly readable to all users.


### Service
Service is a static IP address that represent service or function in your infrastructure.
Natwork abstraction of set of pods to deliver 
Service is a set of Pods and policy to acces that pods. Pods are selected using label selector.
Whenewer service is created kubernetes create edpoints to selected pods by created enpoint resources.
By default, the master assigns a virtual IP address, also known as a cluster IP. To the service from internal IP tables.
With GKE, this is a sign from the clusters VPC network.

Overall, a service provides durable endpoints for Pods. These end points can be accessed by exposing the service internally,
within a cluster Or externally to the outside world.

### Volume

