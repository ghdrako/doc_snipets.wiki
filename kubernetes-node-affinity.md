* https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/
* https://www.densify.com/kubernetes-autoscaling/kubernetes-affinity/

Affinity enables the Kubernetes scheduler to place a pod either on a group of nodes or a pod relative to the placement of other pods. To control pod placements on a group of nodes, a user needs to use node affinity rules. In contrast, pod affinity or pod anti-affinity rules provide the ability to control pod placements relative to other pods. 

Kubernetes Advanced Pod Scheduling Techniques


Technique | Summary
-- | --
Taints and Tolerations | Allowing a Node to control which pods can be run on them and which pods will be repelled.
NodeSelector | Assigning a Pod to a specific Node using Labels
Node Affinity | Similar to NodeSelector but More expressive and flexible such as adding “Required” and “Preferred” Rules
Pod Affinity and Anti-Affinity | Co-locating Pods or Placing Pods away from each other based on Affinity and Anti-Affinity Rules

Node affinity rules use labels on nodes and label selectors in the pod specification file. Nodes don’t have control over the placement. If the scheduler places a pod using the node affinity rule and the rule is no longer valid later (e.g., due to a change of labels), the pod will continue to run on that node. 

There are two types of Node Affinity rules:
* Required
* Preferred

Required rules must always be met for the scheduler to place the pod. With preferred rules the scheduler will try to enforce the rule, but doesn’t guarantee the enforcement.

#### Pod Affinity and Pod Anti-Affinity
Pod Affinity and Anti-Affinity enable the creation of rules that control where to place the pods relative to other pods. A user must label the nodes and use label selectors in pod specifications.

Pod Affinity/Anti-Affinity allows a pod to specify an affinity (or anti-affinity) towards a set of pods. As with Node Affinity, the node does not have control over the placement of the pod.

Affinity rules work based on labels. With an affinity rule, the scheduler can place the pod on the same node as other pods if the label on the new pod matches the label on the other pod.

An anti-affinity rule tells the scheduler not to place the new pod on the same node if the label on the new pod matches the label on another pod. Anti-affinity allows you to keep pods away from each other. Anti-affinity is useful in cases such as: avoiding placing a pod that will interfere in the performance of an existing pod on the same node.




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