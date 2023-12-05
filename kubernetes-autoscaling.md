#### [Vertical Pod Autoscaler (VPA)](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler)

* https://www.kubecost.com/kubernetes-autoscaling/kubernetes-vpa/
* https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler

Dla aplikacji Statefulset - wiaze sie ze restartem poda 

#### [Horizontal Pod Autoscaler (HPA):](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
W deploymencie powstanie nowa replica set i przepina nody
```
apiVersion: autoscaling/v1
kind: HorizontalPodAutoscaler
metadata:
  labels:
    app:
    k8s-app:
  name:
  namespace: dev
spec:
  maxReplicas: 3
  minReplicas: 1
scaleTargetRef:
  apiVersion: apps/v1
  kind: Deployment
  name:
targetCPUutilizationPercentage: 70
```

#### [Cluster Autoscaler (CA):](https://github.com/kubernetes/autoscaler/tree/master/cluster-autoscaler#cluster-autoscaler)
Moze zawisnąć na aplikacjach  które są źle zaprojektowanie i nie chcą się zatrzymać


