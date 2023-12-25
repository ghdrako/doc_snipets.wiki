* https://cloud.google.com/sql/docs/postgres/upgrade-major-db-version-migrate
  * [Database Migration Service (DMS)](https://cloud.google.com/database-migration/docs/postgres/configure-source-database)
  *  exporting data from the current instance and importing that data into a new instance running the later version of PostgreSQL

```
pg_dump \
-U USERNAME \
--format=custom \
--no-owner \
--no-acl \
DATABASE_NAME > DATABASE_NAME.dmp
```

parralel
```
pg_dump \
-U USERNAME \
--format=directory \
--no-owner \
--no-acl \
--jobs=<njobs>
--file=<directory-to-export>
DATABASE_NAME 
```

```
pg_restore \
--list DATABASE_NAME.dmp | sed -E 's/(.* EXTENSION )/; \1/g' >  DATABASE_NAME.toc
```

```
gcloud sql export sql INSTANCE_NAME gs://BUCKET_NAME/sqldumpfile.gz \
--database=DATABASE_NAME \
--offload
```
**The export sql command does not contain triggers or stored procedures, but does contain views**. To export triggers and/or stored procedures, use the [pg_dump](https://www.postgresql.org/docs/current/static/app-pgdump.html) tool.
```
gcloud sql import sql INSTANCE_NAME  gs://BUCKET_NAME/IMPORT_FILE_NAME \
--database=DATABASE_NAME
```
ddd


* https://cloud.google.com/sql/docs/postgres/upgrade-major-db-version-inplace

* logical replication

```
pg_dumpall -h localhost -U myuser — globals-only -f pg_users_roles_backup.sql
```