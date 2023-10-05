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

Log-based metrics derive metric data from the content of log entries. 
There are two kinds of log-based metrics:
* [System-defined log-based metrics](https://cloud.google.com/logging/docs/logs-based-metrics#system_logs-based_metrics), provided by Cloud Logging for use by all Google Cloud projects.
* [User-defined log-based metrics](https://cloud.google.com/logging/docs/logs-based-metrics#user-metrics), created by you to track things in your Google Cloud project that are of particular interest to you.For example, you might create a log-based metric to count the number of log entries that match a given filter.
  * By default, user-defined log-based metrics are calculated from all logs received by the Logging API for the Cloud project, regardless of any [inclusion filters](https://cloud.google.com/logging/docs/routing/overview#inclusion-filters) or [exclusion filters](https://cloud.google.com/logging/docs/routing/overview#exclusions) that might apply to the Cloud project.
  * Preview: You can also create user-defined log-based metrics for a specific log bucket in a Cloud project. Bucket-level log-based metrics are calculated from all logs destined for the bucket, regardless of where they originated. For more information see [Log-based metrics on log buckets](https://cloud.google.com/logging/docs/logs-based-metrics/bucket-lbm).

#### Create a counter metric
```
gcloud logging metrics create METRIC_NAME \
      --description "METRIC_DESCRIPTION" \
      --log-filter "FILTER"

gcloud logging metrics create error_count \
     --description "Errors in syslog." \
     --log-filter "resource.type=gce_instance AND logName:logs/syslog AND severity>=ERROR"
```
#### Manage metrics
```
gcloud logging metrics list
gcloud logging metrics describe METRIC_NAME
gcloud logging metrics update METRIC_NAME --description=DESCRIPTION --log-filter=FILTER
gcloud logging metrics delete METRIC_NAME
```

A _metrics scope_ is a list of projects that are monitored by the project that hosts the metrics scope; the hosting project is called a _scoping project_. By default, each project hosts a metrics scope that includes only itself, so a project is a scoping project for itself. You can also create a multi-project metrics scope for the scoping project. With a multi-project metrics scope, the scoping project can see the metrics from all the projects in the metrics scope. 

log-based metric types:
* Counters: these metrics count the number of log entries that match a specified filter. 
* Distribution: these metrics also count values, but they collect the counts into ranges of values (histogram buckets). 
* Boolean: these metrics capture whether or not a log entry matches a specified filter.

### Logging query language
* https://cloud.google.com/logging/docs/view/logging-query-language
* https://cloud.google.com/logging/docs/view/building-queries
* https://www.codingninjas.com/studio/library/logging-query-language
To write filters for sinks and logs-based metrics, you use the same syntax and expressions that are used to query your logs data.
```
 expression = ["NOT"] comparison { ("AND" | "OR") ["NOT"] comparison }
```
A comparison is either a single value or a Boolean expression:
```
"The cat in the hat"         # global restrictions - Each field of a log entry is compared to the value by implicitly using the has operator.
  resource.type = "gae_app"  # comparison that is a Boolean expression of the form [FIELD_NAME] [OP] [VALUE]
```

Comparisons
[FIELD_NAME] [OP] [VALUE]

[FIELD_NAME]: is the path name of a log entry field. Examples of field names include:
* resource.type
* resource.labels.zone
* resource.labels.project_id
* insertId
* jsonPayload.httpRequest.protocol
* labels."compute.googleapis.com/resource_id"


[OP]: is one of the following comparison operators.
* ``=``           -- equal
* ``!=``          -- not equal
* ``> < >= <=``   -- numeric ordering
* ``:``           -- "has" matches any substring in the log entry field
* ``=~``          -- regular expression search for a pattern
* ``!~``          -- regular expression search not for a pattern


Alternatively: 
```
resource.type = ("gae_app" OR "gce_instance")

resource.type = "gae_app" AND (severity = "ERROR" OR "error")


jsonPayload.cat = ("longhair" OR "shorthair")  # checks that the field cat has the value "longhair" or "shorthair"
jsonPayload.animal : ("nice" AND "pet")        #  checks that the value of the field animal contains both of the words "nice" and "pet", in any order
```


list of log entry fields
```