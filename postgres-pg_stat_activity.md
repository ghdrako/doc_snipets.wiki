* https://www.depesz.com/2022/07/05/understanding-pg_stat_activity/

[pg_stat_activity](https://www.postgresql.org/docs/current/monitoring-stats.html#MONITORING-PG-STAT-ACTIVITY-VIEW) is system view that shows what is currently happening in the DB.


To see all data you need  superuser

This view shows one row for every backend process.

Your session pid:
```
$ SELECT pg_backend_pid();
```

```
$ SELECT pid, backend_type FROM pg_stat_activity ORDER BY backend_type, pid;
  pid   │         backend_type         
────────┼──────────────────────────────
  87715 │ archiver
  87714 │ autovacuum launcher
  87711 │ background writer
  87710 │ checkpointer
 848261 │ client backend
 848405 │ client backend
 848535 │ client backend
 849586 │ client backend
 852004 │ client backend
 853274 │ client backend
  87716 │ logical replication launcher
  87713 │ walwriter
```


The ``pg_stat_activity`` is a view in the ``pg_catalog`` schema showing information related to the current activity of a process, such as the state, the current query, the start time of the query amongst others.

The ``pg_stat_activity`` can be linked with other tables and views such as ``pg_class`` for table names, and ``pg_namespace`` for schema names.

To get the current running queries exceeding one minute from pg_stat_activity. Your query will look like:
```
select * from pg_stat_activity p where (now()-p.query_start) > interval '1 minute'
```