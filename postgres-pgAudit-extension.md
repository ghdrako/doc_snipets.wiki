* https://www.pgaudit.org/
* https://github.com/pgaudit/pgaudit/blob/master/README.md
1. The pgAudit extension must be loaded in [shared_preload_libraries](http://www.postgresql.org/docs/15/runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES).
2. ``CREATE EXTENSION pgaudit`` - The extension installs event triggers which add additional auditing for DDL. pgAudit will work without the extension installed but DDL statements will not have information about the object type and name.
3. pgaudit.log
```
set pgaudit.log = 'read, ddl';

```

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

n the [Logs Explorer](https://cloud.google.com/logging/docs/view/logs-explorer-interface) application, the pgAudit logs can be viewed by selecting the cloudaudit.googleapis.com/data_access log filter.

```
resource.type="cloudsql_database"
logName="projects/<your-project-name>/logs/cloudaudit.googleapis.com%2Fdata_access"
protoPayload.request.@type="type.googleapis.com/google.cloud.sql.audit.v1.PgAuditEntry"
```