### Pods and Volumes
While a pod can contain multiple containers, the best practice is for a pod to contain a single application container, along with optional additional helper containers, as shown in the figure. These helper containers might include init containers that run prior to the main application container in order to perform configuration tasks, or sidecar containers that run alongside the main application container to provide helper services such as observability or management.

In Kubernetes, the term ``volume`` is used to represent access to storage within a pod. By using a volume, the container has the ability to persist data that will outlive the container. A ``volume`` may be accessed by multiple containers in a pod. Each container has its own ``volumeMount`` within the pod that specifies the directory to which it should be mounted, allowing the mount point to differ between containers.

There are multiple cases where you might want to share data between multiple containers in a pod:
* An init container creates a custom configuration file for the particular environment that the application container mounts in order to obtain configuration values.
* The application pod writes logs, and a sidecar pod reads those logs to identify alert conditions that are reported to an external monitoring tool. 
you’ll likely want to avoid situations in which multiple containers are writing to the same volume, because you’ll have to ensure the multiple writers don’t conflict - Kubernetes does not do that for you.

```
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  containers:
  - name: my-app
    image: nginx
    volumeMounts:
    - name: web-data     # volume usage
      mountPath: /app/config
 volumes:
 - name: web-data     # volume definition
```
The configuration to be valid, a volume must be declared before being referenced, and a volume must be used by at least one container in the pod.

```
kubectl apply -f nginx-pod.yaml
kubectl get pod my-pod -o yaml | grep -A 5 " volumes:"
```
```
volumes:
  - emptyDir: {}             # default type of volume using if not specified
    name: web-data
  - name: default-token-2fp89
    secret:
      defaultMode: 420
```

``emptyDir`` is a type of ephemeral volume similar to  Docker ``tempfs`` but in pod scope

Ephemeral volumes can be useful for data infrastructure or other applications that want to create a cache for fast access. Although they do not persist beyond the lifespan of a pod, they can still exhibit some of the typical properties of other volumes for longer-term persistence, such as the ability to snapshot. 

### Configuration volumes
#### ConfigMap Volumes
A ConfigMap is a Kubernetes resource that is used to store configuration values external to an application as a set of name-value pairs.
The resulting configuration data can be mounted into the application as a volume, where it will appear as a directory. Each configuration value is represented as a file, where the filename is the key, and the contents of the file contain the value. 

#### Secret Volumes
A Secret is similar to a ConfigMap, only it is intended for securing access to sensitive data that requires protection. Configuring and accessing Secrets is similar to using ConfigMap, with the additional benefit that Kubernetes helps decrypt the secret upon access within the pod. 

#### Downward API Volumes
The Kubernetes Downward API exposes metadata about pods and containers, either as environment variables or as volumes. This is the same metadata that is used by kubectl and other clients.

The available pod metadata includes the pod’s name, ID, namespace, labels, and annotations. The containerized application might wish to use the pod information for logging and metrics reporting, or to determine database or table names.

The available container metadata includes the requested and maximum amounts of resources such as CPU, memory, and ephemeral storage. The containerized application might wish to use this information in order to throttle its own resource usage.



