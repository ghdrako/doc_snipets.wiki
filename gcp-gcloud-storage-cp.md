dla `gcloud storage cp` uprawnienie `storage.buckets.get` jest wymagane gdy "This permission is required to perform parallel composite uploads if the gcloud CLI property storage/parallel_composite_upload_compatibility_check is set to True."
```
~/projects/gerrit/inv-dev$ gcloud config get-value storage/parallel_composite_upload_compatibility_check
True
~/projects/gerrit/inv-dev$ gcloud config set storage/parallel_composite_upload_compatibility_check False
Updated property [storage/parallel_composite_upload_compatibility_check].
~/projects/gerrit/inv-dev$  gcloud config get-value storage/parallel_composite_upload_compatibility_check
False
```