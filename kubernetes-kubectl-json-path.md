```
kubectl get pods -o json
```

```
.items[].metadata.name  
kubectl get pods -o=jsonpath='{.items[?(@.metadata.labels.name=="web")].metadata.name}'
```


``..`` to print an array
```
kubectl get pods -l name=web -o=jsonpath='{.items..metadata.name}'
```


### Use jq
```
kubectl get pods -o json | jq -r '.items[] | [filter] | [formatted result]' | jq -s '.'
```