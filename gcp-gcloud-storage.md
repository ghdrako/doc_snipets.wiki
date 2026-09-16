---
tags:
  - cloud
  - gcp
---

# GCP gcloud storage

Listuje pliki i katalogi w głównym katalogu
```
gcloud storage ls gs://my-bucket/
```

Listuje wszystkie pliki i katalog
```
gcloud storage ls --recursive gs://my-bucket | grep "fragment_nazwy"
```
