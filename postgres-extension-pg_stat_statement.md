pg_stat_statements is useed for monitoring your queries, and extract information for the historically best to worst performing queries, allowing you to know what queries should be optimized first. This extension can also be used in conjunction with load tests, allowing you to pinpoint queries that contribute to potential bottlenecks in your application.


Setting up pg_stat_statements




```
$ cat postgresql.conf 
pg_stat_statements.max = 10000
pg_stat_statements.track = all
track_activity_query_size = 2048

shared_preload_libraries = 'pg_stat_statements'
```
In Google Cloud SQL, this step above is not required as it is [already supported](https://cloud.google.com/sql/docs/postgres/extensions).

```
CREATE EXTENSION IF NOT EXISTS "pg_stat_statements";
```