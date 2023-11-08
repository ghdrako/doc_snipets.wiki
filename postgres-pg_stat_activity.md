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
“Client backend" is basically your normal connection from application. All other connections are special processes that “do stuff":
* archiver – runs archive_command (or it's equivalent in newer pgs)
* autovacuum launcher – starts autovacuum workers when it's necessary to vacuum/analyze something
* background writer – writes data to tables/indexes in the background
* checkpointer handles [checkpoints](https://www.postgresql.org/docs/current/wal-configuration.html) – basically every now and then writing all modified data to table/index files
* logical replication launcher – manages processes related to logical replication
* walwriter – writes changes in data to WAL

Aside from these you can also see:
* autovacuum worker – actually does some vacuum/analyze work for autovacuum
* logical replication worker – works on logical replication
* parallel worker – special backend started by client backend where query is being processes in parallel
* startup – applies WAL from somewhere, this is the process that is responsible for recovery and streaming/wal replication
* walreceiver – receives wal stream from source in streaming replication setups
* walsender – sends wal via stream to some replica

You can also see some other types if you use specialized extensions.

The ``pg_stat_activity`` is a view in the ``pg_catalog`` schema showing information related to the current activity of a process, such as the state, the current query, the start time of the query amongst others.

The ``pg_stat_activity`` can be linked with other tables and views such as ``pg_class`` for table names, and ``pg_namespace`` for schema names.

To get the current running queries exceeding one minute from pg_stat_activity. Your query will look like:
```
select * from pg_stat_activity p where (now()-p.query_start) > interval '1 minute'
```