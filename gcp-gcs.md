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