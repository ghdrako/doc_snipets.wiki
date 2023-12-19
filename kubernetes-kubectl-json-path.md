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


Function | Description | Example | Result
-- | -- | -- | --
text | the plain text | kind is {.kind} | kind is List
@ | the current object | {@} | the same as input
. or [] | child operator | {.kind}, {['kind']} or {['name\.type']} | List
.. | recursive descent | {..name} | 127.0.0.1 127.0.0.2 myself e2e
\* | wildcard. Get all objects | {.items[*].metadata.name} | [127.0.0.1 127.0.0.2]
[start:end:step] | subscript operator | {.users[0].name} | myself
[,] | union operator | {.items[*]['metadata.name', 'status.capacity']} | 127.0.0.1 127.0.0.2 map[cpu:4] map[cpu:8]
?() | filter | {.users[?(@.name=="e2e")].user.password} | secret
range, end | iterate list | {range .items[*]}[{.metadata.name}, {.status.capacity}] {end} | [127.0.0.1, map[cpu:4]] [127.0.0.2, map[cpu:8]]
'' | quote interpreted string | {range .items[*]}{.metadata.name}{'\t'}{end} | 127.0.0.1 127.0.0.2
\ | escape termination character | {.items[0].metadata.labels.kubernetes\.io/hostname} | 127.0.0.1





### Use jq
```
kubectl get pods -o json | jq -r '.items[] | [filter] | [formatted result]' | jq -s '.'
```