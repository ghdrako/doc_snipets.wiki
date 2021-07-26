## CloudSQL for Postgres
```
resource.type="cloudsql_database"
resource.labels.database_id="<<project-name>>:<<instance-name>>"
textPayload:"select"
```
***
### pgAudit
Enable the **pgaudit** flags https://cloud.google.com/sql/docs/postgres/pg-audit
```
INSTANCE_NAME=sql-playground
gcloud sql instances patch $INSTANCE_NAME --database-flags cloudsql.enable_pgaudit=on`
gcloud sql connect $INSTANCE_NAME
```
Once inside the DB, run this:
```
> CREATE EXTENSION pgaudit;
```
Then back in gcloud land:
```
gcloud sql instances patch $INSTANCE_NAME --database-flags \
  cloudsql.enable_pgaudit=on,pgaudit.log=all
```

```
resource.type="cloudsql_database"
logName="projects/<your-project-name>/logs/cloudaudit.googleapis.com%2Fdata_access"
protoPayload.request.@type="type.googleapis.com/google.cloud.sql.audit.v1.PgAuditEntry"

```

Disabling auditing
```
gcloud sql instances patch $INSTANCE_NAME --database-flags \
  cloudsql.enable_pgaudit=off
```
```
DROP EXTENSION pgaudit;
```