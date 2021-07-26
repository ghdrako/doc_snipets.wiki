## CloudSQL for Postgres
```
resource.type="cloudsql_database"
resource.labels.database_id="<<project-name>>:<<instance-name>>"
textPayload:"select"
```
***
### pgAudit
Important: Audit logs are temporarily written to the disk of their instance, taking up disk space. Disk space is affected before logs are sent to Cloud Logging.

Selectively record and track SQL operations performed against a given database instance. The extension provides you with auditing capabilities to monitor and record a select subset of operations.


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

***
### Processing log in BigQuery

https://cloud.google.com/bigquery/docs/reference/auditlogs


### Log Based Metrics
https://cloud.google.com/logging/docs/logs-based-metrics/
https://cloud.google.com/logging/docs/logs-based-metrics/counter-metrics