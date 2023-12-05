* https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/
* https://www.densify.com/kubernetes-autoscaling/kubernetes-affinity/

Na nodzie - taint - zabrania uruchamiac sie podom chyba ze maja tolerancje na danego tainta
```
taints:
  - effect: NoSchedule
    key: harvester
    value: harvester
```
W podzie - wskazanie na ktorej maszynie pod ma sie uruchomic
```
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: cloud.google.com/gke-nodepool
            operator: In
            values:
            - batch-harvester
```
W podzie - wskazanie tolerancji na tainta z noda
```
tolerations:
  - effect: NoSchedule
    key: harvester
    operator: Equal
    value: harvester
  - effect: NoExecute
    key: node.kubernetes.io/not-ready
    operator: Exists
    tolerationSeconds: 300
  - effect: NoExecute
    key: node.kubernetes.io/unreachable
    operator: Exists
    tolerationSeconds: 300
```


Node affinity is one of the mechanisms Kubernetes provides to define where Kubernetes should schedule a pod.

Node affinity is conceptually similar to nodeSelector, allowing you to constrain which nodes your Pod can be scheduled on based on node labels. There are two types of node affinity:
* ``requiredDuringSchedulingIgnoredDuringExecution``: The scheduler can't schedule the Pod unless the rule is met. This functions like nodeSelector, but with a more expressive syntax.
* ``preferredDuringSchedulingIgnoredDuringExecution``: The scheduler tries to find a node that meets the rule. If a matching node is not available, the scheduler still schedules the Pod.

``IgnoredDuringExecution`` means that if the node labels change after Kubernetes schedules the Pod, the Pod continues to run.

You can specify node affinities using the .spec.affinity.nodeAffinity field in your Pod spec.

```
apiVersion: v1
kind: Pod
metadata:
  name: with-node-affinity
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - antarctica-east1
            - antarctica-west1
      preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 1
        preference:
          matchExpressions:
          - key: another-node-label-key
            operator: In
            values:
            - another-node-label-value
  containers:
  - name: with-node-affinity
    image: registry.k8s.io/pause:2.0
```

* https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/
* https://blog.kubecost.com/blog/kubernetes-taints/

**Taints** are a Kubernetes **node property** that enable nodes to repel certain pods. **Tolerations** are a Kubernetes **pod property** that allow a pod to be scheduled on a node with a matching taint.


Add taint to node:
```
$ kubectl taint nodes <node name> <taint key>=<taint value>:<taint effect>
```
Remove taint
```
kubectl taint nodes <node name> <taint key>:<taint effect>-
```

The taint effect defines how a tainted node reacts to a pod without appropriate toleration. It must be one of the following effects;
* ``NoSchedule`` — The pod will not get scheduled to the node without a matching toleration.
* ``NoExecute``  — This will immediately evict all the pods without the matching toleration from the node.
* ``PerferNoSchedule`` — This is a softer version of NoSchedule where the controller will not try to schedule a pod with the tainted node. However, it is not a strict requirement.
```
kubectl taint nodes minikube-m02 gpu=true:NoSchedule
```

Add tolerations

Equal Operator
```
tolerations:
- key: "<taint key>"
  operator: "Equal"
  value: "<taint value>"
  effect: "<taint effect>"
```
Exists Operator
```
tolerations:
- key: "<taint key>"
  operator: "Exists"
  effect: "<taint effect>"
```


```
kubectl taint nodes node1 key1=value1:NoSchedule
```

The taint has key key1, value value1, and taint effect NoSchedule. This means that no pod will be able to schedule onto node1 unless it has a matching toleration.

To remove the taint
```
kubectl taint nodes node1 key1=value1:NoSchedule-
```

You specify a toleration for a pod in the PodSpec. Both of the following tolerations "match" the taint created by the kubectl taint line above, and thus a pod with either toleration would be able to schedule onto node1:
```
tolerations:
- key: "key1"
  operator: "Equal"
  value: "value1"
  effect: "NoSchedule"

tolerations:
- key: "key1"
  operator: "Exists"
  effect: "NoSchedule"
```