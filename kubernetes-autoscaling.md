#### [Vertical Pod Autoscaler (VPA)](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler)

* https://www.kubecost.com/kubernetes-autoscaling/kubernetes-vpa/
* https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler

Dla aplikacji Statefulset - wiaze sie ze restartem poda 

The VPA controller observes the resource usage of an application. Then, using that usage information as a baseline, VPA recommends a lower bound, an upper bound, and target values for resource requests for those application pods.

Depending on how you configure VPA, it can either:
* Apply the recommendations directly by updating/recreating the pods (``updateMode = auto``).
* Store the recommended values for reference (``updateMode = off``).
* Apply the recommended values to newly created pods only (``updateMode = initial``).

Keep in mind that updateMode = auto is ok to use in testing or staging environments but not in production. The reason is that the pod restarts when VPA applies the change, which causes a workload disruption.

We should set updateMode = off in production, feed the recommendations to a capacity monitoring dashboard such as [Grafana](https://grafana.com/), and apply the recommendations in the next deployment cycle.

Example 

* Deployment
```
apiVersion: apps/v1
  kind: Deployment
  metadata:
    name: nginx-deployment
    labels:
      app: nginx
  spec:
    replicas: 2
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
          image: nginx:1.7.8
          ports:
          - containerPort: 80
```
* VPA resources
```
apiVersion: autoscaling.k8s.io/v1beta1
  kind: VerticalPodAutoscaler
  metadata:
    name: nginx-deployment-vpa
  spec:
    targetRef:
      apiVersion: "apps/v1"
      kind:       Deployment
      name:       nginx-deployment
    updatePolicy:
      updateMode: "Off"
```
Note that the **update mode is set to off**. Once the configuration is applied, get the VPA recommendations by using the ``kubectl describe vpa nginx-deployment-vpa`` command.

The recommended resource requests will look like this:
```
recommendation:
  containerRecommendations:
  - containerName: nginx
    lowerBound:
      cpu: 40m
      memory: 3100k
    target:
      cpu: 60m
      memory: 3500k
    upperBound:
      cpu: 831m
      memory: 8000k
```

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


