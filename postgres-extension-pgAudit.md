* https://www.pgaudit.org/
* https://github.com/pgaudit/pgaudit/blob/master/README.md
* https://cloud.google.com/sql/docs/postgres/pg-audit

Since logs are generally stored with the OS this may lead to disk space being exhausted very quickly. In cases where it is not possible to limit audit logging to certain tables, be sure to assess the performance impact while testing and allocate plenty of space on the log volume. This may also be true for OLTP environments. Even if the insert volume is not as high, the performance impact of audit logging may still noticeably affect latency.

To limit the number of relations audit logged for SELECT and DML statements, consider using object audit logging (see [Object Auditing](https://github.com/pgaudit/pgaudit/blob/master/README.md#object-audit-logging)). Object audit logging allows selection of the relations to be logged allowing for reduction of the overall log volume. However, when new relations are added they must be explicitly added to object audit logging. A programmatic solution where specified tables are excluded from logging and all others are included may be a good option in this case.

#### Install
1. The pgAudit extension must be loaded in [shared_preload_libraries](http://www.postgresql.org/docs/15/runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES).
2. ``CREATE EXTENSION pgaudit`` - The extension installs event triggers which add additional auditing for DDL. pgAudit will work without the extension installed but DDL statements will not have information about the object type and name.
3. pgaudit.log
```
set pgaudit.log = 'read, ddl';

```

```
SELECT name,setting FROM pg_settings WHERE name LIKE 'pgaudit%';
```

Opis parametrow w https://github.com/pgaudit/pgaudit/blob/master/README.md

Object audit logging logs statements that affect a particular relation. Only SELECT, INSERT, UPDATE and DELETE commands are supported. TRUNCATE is not included in object audit logging.

Object audit logging is intended to be a finer-grained replacement for pgaudit.log = 'read, write'.


### CloudSQL
The steps for audit logging using the pgAudit extension include:
1. Enabling the cloudsql.enable_pgaudit flag in Cloud SQL - Note: Changing the value of the cloudsql.enable_pgaudit flag [restarts](https://cloud.google.com/sql/docs/postgres/start-stop-restart-instance#restart) the instance.
```
gcloud sql instances patch [INSTANCE_NAME] --database-flags cloudsql.enable_pgaudit=on
```
2. Running a command to create the pgAudit extension.
```
CREATE EXTENSION pgaudit;
SELECT * FROM pg_extension;
```
3. Setting values for the pgaudit.log flag.
```
gcloud sql instances patch [INSTANCE_NAME] --database-flags \
  cloudsql.enable_pgaudit=on,pgaudit.log=all
```

**Note** The database instance is **restarted** whenever the database flag value for cloudsql.enable_pgaudit is changed.

The generated pgAudit logs for a given instance are sent to Cloud Logging as [Data Access audit logs](https://cloud.google.com/logging/docs/audit#data-access). Users can view the generated pgAudit logs through the [Logs Explorer](https://cloud.google.com/logging/docs/view/logs-explorer-interface) application.

In the [Logs Explorer](https://cloud.google.com/logging/docs/view/logs-explorer-interface) application, the pgAudit logs can be viewed by selecting the cloudaudit.googleapis.com/data_access log filter.

Alternatively, you can use the following query to show all pgAudit logs for a given Cloud SQL project:
```
resource.type="cloudsql_database"
logName="projects/<your-project-name>/logs/cloudaudit.googleapis.com%2Fdata_access"
protoPayload.request.@type="type.googleapis.com/google.cloud.sql.audit.v1.PgAuditEntry"
```