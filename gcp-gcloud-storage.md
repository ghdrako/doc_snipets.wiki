Listuje pliki i katalogi w glownym katalogu
```
gcloud storage ls gs://my-bucket/
```

Lituje wszystkie pliki i katalog
```
gcloud storage ls --recursive gs://my-bucket | grep "fragment_nazwy"
```
