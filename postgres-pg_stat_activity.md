The ``pg_stat_activity`` is a view in the ``pg_catalog`` schema showing information related to the current activity of a process, such as the state, the current query, the start time of the query amongst others.

The ``pg_stat_activity`` can be linked with other tables and views such as ``pg_class`` for table names, and ``pg_namespace`` for schema names.

To get the current running queries exceeding one minute from pg_stat_activity. Your query will look like:
```
select * from pg_stat_activity p where (now()-p.query_start) > interval '1 minute'
```