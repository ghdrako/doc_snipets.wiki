show the existing labels on each node in our cluster 
```
k get no --show-labels
```
apply a label to a node
```
k label no kind-worker disktype=ssd
```
Now that the worker node is labeled, we can add the node
selector to our Pod YAML to ensure that the Pod gets scheduled to
this newly labeled node.

```
   ...
   spec:
     ...
     nodeSelector:
       disktype: ssd
     ...
```
```
k apply -f ssd-pod.yaml
```

Show on witch node scheduled
```
k get po -o wide
```