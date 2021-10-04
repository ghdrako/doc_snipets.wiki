Recursively copy all your objects from the source bucket to the destination bucket
```
gsutil cp -r gs://SOURCE_BUCKET/* gs://DESTINATION_BUCKET
gsutil -m cp -r gs://gcs-bucket-name/batch gcs-bucket-name-local
```
-m option -  perform a parallel multi-threaded/multi-processing copy

List buckets
```
gsutil ls
```
Viewing the IAM policy for a bucket
```
gsutil iam get gs://BUCKET_NAME
```

```
gcloud projects get-iam-policy my_project
```

```
gcloud projects add-iam-policy-binding xxx --member "serviceAccount:xxx@xxx.iam.gserviceaccount.com" --role "roles/storage.objectViewer"
```

Versioning
```
gsutil versioning set (on|off) gs://<bucket_name>...
gsutil versioning get gs://<bucket_name>...   # Enable or suspend 

# When Bucket versioning is enabled, we can get all versions of a file by typing
gsutil ls -a gs://path/to/file

```