* https://kubernetes.io/docs/tasks/access-application-cluster/port-forward-access-application-cluster/
Use Port Forwarding to Access Applications in a Cluster
```
kubectl port-forward <pod-name> 28015:27017
kubectl port-forward pods/<pod-name> 28015:27017
kubectl port-forward deployment/<deployment-name> 28015:27017
kubectl port-forward replicaset/<rs_name> 28015:27017
kubectl port-forward service/<srv_name> 28015:27017
```
Note: kubectl port-forward does not return. To continue with the exercises, you will need to open another terminal.

Optionally let kubectl choose the local port
```
kubectl port-forward deployment/mongo :27017
```
Note: kubectl port-forward is implemented for TCP ports only. Not support UDP port.