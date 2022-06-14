```
# Add cluster credentials to $HOME/.config/config
gcloud container  clusters \
get-credentials [CLUSTER_NAME] \
--zone [ZONE_NAME]

```
kubectl - tool to administer inside cluster. But is not for create cluster, change cluster shape


```
gcloud container clusters resize #  increase the number of nodes in the
cluster
```

### Node pool
Node pools is subset of node clusters that share configuration ex ammout of memory,cpu generation 

### [Cluster autoscaler](https://cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler)
GKE's cluster autoscaler automatically resizes the number of nodes in a given node pool, based on the demands of your workloads.
```
gcloud container clusters create example-cluster \
  --num-nodes 2 \
  --zone us-central1-a \
  --node-locations us-central1-a,us-central1-b,us-central1-f \
  --enable-autoscaling --min-nodes 1 --max-nodes 4
```