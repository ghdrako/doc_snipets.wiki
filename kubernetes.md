Master node:
* **API server**: Exposes the Kubernetes API. It is the frontend of the control plane. In example kubectl transform commands to API request to kube apiserver and convert respons to kubectl response
* **Controller manager**: Multiple controllers are responsible for the overall health of the cluster.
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

### Pod
```
apiVersion: apps/v1
kind: Pod
metadata:
  name: nginx-deployment
  labels:
    app: nginx
spec:
  containers:
  - name: nginx
    image: nginx:latest
  ports:
  - containerPort: 80
```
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