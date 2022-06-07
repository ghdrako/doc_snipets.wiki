kubernetes kubectl

```
kubectl --help
```

#### Getting Information about a Cluster
```
kubectl cluster-info
kubectl api-versions
kubectl api-resources
```
#### Working with Nodes
```
kubectl get nodes
kubectl describe node gke-kubectl-lab-default-pool-b3c7050d-6s1l
kubectl top nodes  # resource usage
kubectl cordon gke-kubectl-lab-default-pool-b3c7050d-8jhj # no new pods will be scheduled onto that node, but whatever pods are running there will stay running on that node
kubectl uncordon gke-kubectl-lab-default-pool-b3c7050d-8jhj
kubectl drain gke-kubectl-lab-default-pool-b3c7050d-8jhj --ignore-daemonsets –force #  remove/evict all pods from a node that is going to be deleted, upgraded, or rebooted, for example
kubectl delete node gke-kubectl-lab-default-pool-b3c7050d-8jhj
```
#### Application Management
```
kubectl create deployment
kubectl get deployment
kubectl get pods
kubectl delete deployment nginx
kubectl apply –f deployment.yaml
kubectl get deployment nginx -o yaml > deployment.yaml
kubectl expose deployment nginx --port=80 --target-port=80
kubectl get service
kubectl describe service nginx
kubectl apply –f service.yaml
kubectl get service nginx -o yaml
kubectl get service nginx -o yaml > service.yaml
# Scaling up an application
kubectl scale deployment nginx –replicas=2

# Deploying a new application version
kubectl set image deployment nginx nginx=nginx:1.19.0 --record
kubectl rollout status deployment 
kubectl rollout history deployment nginx
kubectl rollout undo deployment nginx –to-revision=1





```
```
deployment.yaml:
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx:1.18.0
        imagePullPolicy: IfNotPresent
        name: nginx
```

```
service.yaml:
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  type: ClusterIP
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx
```