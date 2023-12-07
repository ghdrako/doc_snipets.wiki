* https://kind.sigs.k8s.io/
* https://github.com/salaboy/platforms-on-k8s/tree/main/chapter-2#creating-a-local-cluster-with-kubernetes-kind
* https://kind.sigs.k8s.io/docs/user/quick-start/#settings-for-docker-desktop
### KinD Kubernetes in Docker


kind runs a local Kubernetes cluster by using Docker containers as “nodes”. kind uses the [node-image](https://kind.sigs.k8s.io/docs/design/node-image) to run Kubernetes artifacts, such as kubeadm or kubelet. The node-image in turn is built off the [base-image](https://kind.sigs.k8s.io/docs/design/base-image), which installs all the dependencies needed for Docker and Kubernetes to run in a container.


#### Prerequisites
* Docker (Desktop)
* Go
* Kubectl (installed through Docker Desktop)

#### install chocolatey
```
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))
```

```
choco install docker-desktop -y
choco install golang -y
shutdown -r 
choco install kind -y
```

```
kind create cluster
```

#### Configuring Your kind Cluster 
```
kind create cluster --config kind-example-config.yaml
```
Multi-node cluster:
```
# three node (two workers) cluster config
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
- role: worker
- role: worker
```