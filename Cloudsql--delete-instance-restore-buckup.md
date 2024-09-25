* https://geko.cloud/en/gcp-cloud-sql-recover-database/
#### Delete instance
All data on an instance, including backups, is permanently lost when that instance is deleted. To preserve your data, [export it to Cloud Storage](https://cloud.google.com/sql/docs/postgres/import-export) before you delete it.
```
gcloud sql instances delete INSTANCE_NAME --project=PROJECT_ID
```

#### Create an on-demand backup
```
gcloud sql backups create --async --instance=INSTANCE_NAME [--location=BACKUP_LOCATION] [--description="opis"]
```

#### Buckup list
```
gcloud sql backups list --instance INSTANCE_NAME
gcloud sql backups describe BACKUP_ID --instance INSTANCE_NAME
```