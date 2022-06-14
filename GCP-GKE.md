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