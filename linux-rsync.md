rsync
Rsync umożliwia skopiowanie na inną maszynę kompletu katalogów, podkatalogów oraz plików zawartych w określonej ścieżce


```
apt-get update && apt-get install rsync
```

```
rsync –dry-run –remove-source-files -avz -e \
„ssh” –progress \
${DESTINATION_DIR} \
${REMOTE_USER}@${REMOTE_SERVER}:${REMOTE_DIR}
```