#### gcloud storage cp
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