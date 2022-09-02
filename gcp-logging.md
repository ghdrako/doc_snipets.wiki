```
gcloud logging logs list # View the available logs on the system
gcloud logging logs list --filter="compute"  # View the logs that relate to compute resources
gcloud logging read "resource.type=gce_instance" --limit 5 # Read the logs related to the resource type of gce_instance
gcloud logging read "resource.type=gce_instance AND labels.instance_name='gcelab2'" --limit 5 # Read the logs for a specific virtual machine:
```


### Sample Queries
https://cloud.google.com/logging/docs/view/query-library-preview?hl=it#sql-filters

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

Create a counter metric
```
gcloud logging metrics create METRIC_NAME \
      --description "METRIC_DESCRIPTION" \
      --log-filter "FILTER"

gcloud logging metrics create error_count \
     --description "Errors in syslog." \
     --log-filter "resource.type=gce_instance AND logName:logs/syslog AND severity>=ERROR"
```

### Logging query language
To write filters for sinks and logs-based metrics, you use the same syntax and expressions that are used to query your logs data.
```
 expression = ["NOT"] comparison { ("AND" | "OR") ["NOT"] comparison }
```
A comparison is either a single value or a Boolean expression:
```
"The cat in the hat"         # global restrictions - Each field of a log entry is compared to the value by implicitly using the has operator.
  resource.type = "gae_app"  # comparison that is a Boolean expression of the form [FIELD_NAME] [OP] [VALUE]
```

list of log entry fields
```