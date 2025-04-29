* https://cloud.google.com/sdk/gcloud/reference/storage/cp
#### gcloud storage cp
`gcloud storage cp` to nowa, natywna wierszowa komenda Google Cloud CLI do transferu danych, która w testach wykazuje znacznie wyższą wydajność niż tradycyjne `gsutil cp` (np. do 94 % szybsze pobieranie i 57 % szybsze wysyłanie dużych plików) dzięki zaawansowanej równoległości i nowej bibliotece haszującej, a Google oficjalnie rekomenduje ją jako domyślny sposób interakcji z Cloud Storage
[Google Cloud](https://cloud.google.com/storage/docs/gsutil?utm_source=chatgpt.com)
[Google Cloud Community](https://www.googlecloudcommunity.com/gc/Community-Hub/gsutils-vs-gcloud-storage-performance/m-p/598434?utm_source=chatgpt.com)
Mimo to gsutil cp pozostaje bogatsze w opcje (np. rozbudowane wzorce wildcard, zarządzanie ACL, synchronizacja katalogów), a w niektórych scenariuszach – szczególnie przy bardzo specyficznych potrzebach – nadal może być lepszym wyborem
[download.huihoo.com](https://download.huihoo.com/google/gdgdevkit/DVD1/developers.google.com/storage/docs/gsutil/commands/cp.html?utm_source=chatgpt.com)


#### Permissions

* https://cloud.google.com/storage/docs/access-control/iam-gcloud
* Uprawniena dla cp
```
storage.objects.get (for the source objects)
storage.buckets.get12 (for the destination bucket)
storage.objects.list4 (for the destination bucket)
storage.objects.create (for the destination bucket)
storage.objects.delete5 (for the destination bucket)
```

dla `gcloud storage cp` uprawnienie `storage.buckets.get` jest wymagane gdy "This permission is required to perform parallel composite uploads if the gcloud CLI property storage/parallel_composite_upload_compatibility_check is set to True."
```
~/projects/gerrit/inv-dev$ gcloud config get-value storage/parallel_composite_upload_compatibility_check
True
~/projects/gerrit/inv-dev$ gcloud config set storage/parallel_composite_upload_compatibility_check False
Updated property [storage/parallel_composite_upload_compatibility_check].
~/projects/gerrit/inv-dev$  gcloud config get-value storage/parallel_composite_upload_compatibility_check
False
```