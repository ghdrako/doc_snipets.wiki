To interact with the Kubernetes cluster using the **kubernetes.core** Ansible collection.
The kubernetes.core collection is not included in the Ansible Core, which includes
only the ansible.builtin collection. 

You can verify the presence of the kubernetes.core Ansible collection using the
following ansible-galaxy command:
```
$ ansible-galaxy collection list
```
The collection requires Python 3 installed in your system and the kubernetes Python
library.
```
pip3 install PyYAML jsonpatch kubernetes
```



Name | Description
---  | ------
helm | Add, update, and delete Kubernetes packages using the package manager Helm
helm_info | Obtain information about a Helm package deployed into the Kubernetes cluster
helm_plugin | Add, update, and delete Helm plugins
helm_plugin_info | Obtain information about your Helm plugins
helm_plugin_info | Obtain information about your Helm plugins
helm_repository | Add, update, and delete Helm repositories
helm_template | Render Helm chart templates
k8s | Interact with the Kubernetes (K8s) objects
k8s_cluster_info | Obtain Kubernetes clusters, any APIs available, and their respective versions
k8s_cp | Copy files and directories to and from a pod
k8s_drain | Set drain, cordon, or uncordon for a node in the Kubernetes cluster
k8s_exec | Execute a command in a pod
k8s_info | Obtain information about Kubernetes objects
k8s_json_patch | Apply JSON patch operations to existing Kubernetes objects
k8s_log | Fetch logs from a Kubernetes resource
K8s_rollback | Roll back Kubernetes object deployments and DaemonSets
k8s_scale | Set the scale parameter for a deployment, ReplicaSet, replication controller, or job
k8s_service | Add, update, and delete services on Kubernetes
k8s_taint | Set the taint attribute for a node in a Kubernetes cluster
kubectl | Execute commands in Pods on a Kubernetes cluster (connection plugin)
k8s_config_resource_namer | Generate resource names for the given resource of type ConfigMap, Secret (filter plugin)
k8s | Fetch containers and services for one or more Kubernetes clusters and group by cluster name, namespace, namespace_services, namespace_pods, and labels (inventory plugin)
k8s | Provide access to the full range of Kubernetes APIs (lookup plugin)
kustomize | Use the kustomization.yaml file to build a set of Kubernetes resources (lookup plugin)