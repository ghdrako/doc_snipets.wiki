* https://www.timescale.com/blog/identify-postgresql-performance-bottlenecks-with-pg_stat_statements/

pg_stat_statements is useed for monitoring your queries, and extract information for the historically best to worst performing queries, allowing you to know what queries should be optimized first. This extension can also be used in conjunction with load tests, allowing you to pinpoint queries that contribute to potential bottlenecks in your application.

pg_stat_statements is included in the contrib module, so it ships with standard Postgres, but might not be automatically enabled:

1. If you're using a managed Postgres system such as [Crunchy Bridge](https://www.crunchydata.com/products/crunchy-bridge/), pg_stat_statements may have already been added in postgresql.conf. (Tip: run SHOW shared_preload_libraries; to check.) In that case you can skip to the next step.
2. Log back in to Postgres. In the database which you want to access pg_stat_statements, run:
```
CREATE EXTENSION pg_stat_statements;
```

#### Setting up pg_stat_statements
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


#### Reset stats:
```
SELECT pg_stat_reset(); -- Local database
SELECT pg_stat_statements_reset(); -- For Google Cloud SQL
```
Useful after a significant optimization effort to see if the new query performs better.



#### Usage
View pg_stat_statements

```
\d pg_stat_statements
SELECT * FROM pg_stat_statements;
```


```
SELECT
  (total_exec_time / 1000 / 60) as total_min,
  mean_exec_time as avg_ms,
  calls,
  query
FROM pg_stat_statements
ORDER BY 1 DESC
LIMIT 500;
```
columns that will be the most useful for spotting potential problems with your queries.
* calls: the number of times this query has been called.
* total_exec_time: the total time spent executing the query, in milliseconds.
* rows: the total number of rows retrieved by this query.
* shared_blks_hit: the number of blocks already cached when read for the query.
* shared_blks_read: the number of blocks that had to be read from the disk to satisfy all calls for this query form.

Three quick reminders about the data columns above:
*  All values are cumulative since the last time the service was started, or a superuser manually resets the values.
*  All values are for the same query form after parameterizing the query and based on the resulting hashed queryid.
*  The current configuration for Timescale Cloud services does not track query planning statistics because of the small added overhead. We may allow this through user configuration in the future.

Long-Running Queries
```
SELECT calls, 
	mean_exec_time, 
	query
FROM pg_stat_statements
WHERE calls > 500
AND shared_blks_hit > 0
ORDER BY mean_exec_time DESC
LIMIT 10;
```

Hit Cache Ratio
```
SELECT calls, 
	shared_blks_hit,
	shared_blks_read,
	shared_blks_hit/(shared_blks_hit+shared_blks_read)::NUMERIC*100 hit_cache_ratio,
	query
FROM pg_stat_statements
WHERE calls > 500
AND shared_blks_hit > 0
ORDER BY calls DESC, hit_cache_ratio ASC
LIMIT 10;
```

Queries With High Standard Deviation
```
SELECT calls, 
	min_exec_time,
	max_exec_time, 
	mean_exec_time,
	stddev_exec_time,
	(stddev_exec_time/mean_exec_time) AS coeff_of_variance,
	query
FROM statements
WHERE calls > 500
AND shared_blks_hit > 0
ORDER BY mean_exec_time DESC
LIMIT 10;
```



#### Note on I/O stats

A tip from my colleague Greg Smith: if you want to use the block read and write time (blk_read_time and blk_write_time) statistics, you also need to turn on the track_io_timing parameter in postgresql.conf. That's recommended if you want all the features pg_stat_statements can deliver. It's disabled by default because timing things is very slow on some systems.

To check how fast the timers in your system are, use the [pg_test_timing](https://www.postgresql.org/docs/current/pgtesttiming.html) utility. The overhead of collecting all this timing data is low for most hardware.

I hadn't enabled track_io_timing, so we've focused on more simple examples for now. Do keep an eye out for a future deep dive into this topic on our blog.


#### Logs
query texts are "kept in an external disk file, and do not consume shared memory" (taken from the official docs). pgstat_statements should leave only a relatively small footprint on your system especially compared to logging _all of the things. That said, you could also make sure to set a lower threshold on pg_stat_statements.max, or set only certain types of statements to be tracked using the pg_stat_statements.track parameters.