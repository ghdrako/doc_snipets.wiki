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


* https://cloud.google.com/sql/docs/postgres/upgrade-major-db-version-inplace