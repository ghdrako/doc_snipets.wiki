 Verify your Kubernetes cluster
```
kubectl get nodes
```
External IP is none - but is ip host machine or simply localhost


Show kubernetes container  - by default docker container ls not show 
```
docker info
```

In linux within winows we can manage k8 from Docker Desctop

#### [Docker for Windows stuck at “Kubernetes is Starting”](https://stackoverflow.com/questions/66364587/docker-for-windows-stuck-at-kubernetes-is-starting)
* https://stackoverflow.com/questions/55361963/kubernetes-is-starting-forever-error-on-windows-10
```
Do usuniecia
C:\Users\<your_user_name>\AppData\Local\Docker\pki 
.kube
```