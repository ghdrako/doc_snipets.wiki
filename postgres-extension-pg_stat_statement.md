Setting up pg_stat_statements


```
$ cat postgresql.conf 
pg_stat_statements.track = all
shared_preload_libraries = 'pg_stat_statements'
```

```
CREATE EXTENSION IF NOT EXISTS "pg_stat_statements";
```