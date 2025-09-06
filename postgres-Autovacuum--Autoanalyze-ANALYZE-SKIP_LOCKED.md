* https://github.com/ghdrako/doc_snipets/wiki/postgres-vacuume-analyze
* https://www.postgresql.org/docs/current/runtime-config-autovacuum.html
* https://andreigridnev.com/blog/2016-04-01-analyze-reindex-vacuum-in-postgresql/
* https://www.postgresql.org/docs/current/routine-vacuuming.html
* https://www.postgresql.org/docs/current/sql-vacuum.html 
* https://www.postgresql.org/docs/current/storage-vm.html
* https://www.cybertec-postgresql.com/en/postgresql-autovacuum-insert-only-tables/
```
VACUUM [ FULL ] [ FREEZE ] [ VERBOSE ] [ ANALYZE ] [ table_and_columns [, ...] ]
```

The VACUUM command removes dead tuples but does not release the unused space back to the operating system. Instead, it marks the space as available for
future use by new rows. The syntax is `VACUUM table_name`. It can run concurrently with other database operations, making it less disruptive and non-blocking, and does not cause any downtime.

VACUUM FULL reclaims the unused space and returns it to the operating system. It is more aggressive than VACUUM by holding exclusive locks on a table before vacuuming. It physically shrinks the table by compacting it. Due to its Blocking operation, it is not suitable to run on large tables in production,  as the locking can be very disruptive for production operations. It is typically used when tables have become very bloated or significant space needs to be
reclaimed.
The syntax is `VACUUM [FULL] [FREEZE] [VERBOSE] [ANALYZE][table_name];`

The `FULL` option rewrites the entire table to reclaim all unused space, which is returned to the operating system. Transaction ID wraparound is prevented by using the FREEZE option. The VERBOSE option reviews details about the VACUUM process when it is running. The ANALYZE option updates PostgreSQL statistics for the query planner to produce a good execution plan while vacuuming the table.

Note that `VACUUM` or `VACUUM FULL` can be executed on an entire database or single tables. For the entire database, these commands are executed without specifying the table name.
Entire database vacuuming:
```
VACUUM;
VACUUM FULL;
```

For individual tables:
```
VACUUM table_name;
VACUUM FULL table_name;
VACUUM ANALYZE table_name; --This will update the statistics for the query planner.
VACUUM VERBOSE table_name; -- Will show details of the vacuuming process.
```



Show global vacum parameters
```
select * FROM pg_settings where name like '%vacuum%';
```
show vacuum parameters on table
```
SELECT
  split_part(opt, '=', 1) AS parameter,
  split_part(opt, '=', 2) AS value
FROM pg_catalog.pg_class c
  JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
  CROSS JOIN unnest(coalesce(c.reloptions, ARRAY[]::text[])) AS t(opt)
WHERE n.nspname = 'public'        -- your schema
  AND c.relname  = 'your_table';  
```

#### Autovacum
Autovacuum can be thought of as the “garbage collection” process for PostgreSQL. 

Autovacuum is a background scheduler that runs `VACUUM` workers for each table. The scheduler process runs by default when PostgreSQL starts.
 Autovacuum thresholds are configurable and are considered conservative by default. Thresholds can be tuned using various parameters.. When Autovacuum runs a worker on a table, it uses a SHARE UPDATE EXCLUSIVE lock mode. This lock type is both an “exclusive” lock and a “shared” lock.Access for reads of the table is shared, while access for writes (like updates) is exclusive.


PostgreSQL database tables are auto-vacuumed by default when 20% of the rows plus 50 rows are inserted, updated, or deleted. Tables are auto-analyzed when a threshold is met for 10% of the rows plus 50 rows. For example, a table with 10000 rows is not auto-vacuumed until 2050 rows are inserted, updated, or deleted. That same table is auto-analyzed when 1050 rows are inserted, updated, or deleted. 


Autovacuum does not recover the disk space taken up by dead tuples.When Autovacuum processes dead tuples, the space they used is marked for re-use and the visibility map (VM) is updated.The visibility map is a data structure that tracks information about heap (table) pages.

 information about the last time the ebk schema tables were vacuumed or analyzed:
```
select relname,last_vacuum, last_autovacuum, last_analyze, vacuum_count, autovacuum_count,
  last_autoanalyze from pg_stat_user_tables where schemaname = 'ebk' order by relname ASC;
```

#### Autovacuum Database Parameters
Parameter Name | Original Value | Tuned Value
---- | ---- | ---- 
autovacuum_vacuum_scale_factor | 0.2 | 0.01
autovacuum_vacuum_cost_limit | 200 | 2000
autovacuum_vacuum_cost_delay | 20ms | 2ms

The parameters `autovacuum_vacuum_threshold` and `autovacuum_vacuum_scale_factor` are related to the amount of dead tuples as a fraction of the total tuples. These values express a threshold that when exceeded, acts as triggering logic for a vacuum worker to run.
These values may be changed for all tables or on individual tables. Changing the value first for individual tables that are heavily updated is a good place to start.
The default scale factor value is 0.2. This means that when 20 percent of the table size is made up of dead tuples, VACUUM is triggered for that table.
A good place to start is by following a common recommendation to lower the autovacuum_scale_factor so that VACUUM runs when there are fewer dead tuples. A value of 0.01 (1 percent) or even less causes VACUUM to run earlier than it would have otherwise.This parameter can be changed as the owner user. 
```
ALTER   TABLE  trips  SET  (autovacuum_vacuum_scale_factor = 0.01);
```

The parameter `autovacuum_vacuum_cost_limit` specifies a cost of work that Autovacuum completes before it stops running (and goes to sleep). Raising this value increases the cost before Autovacuum stops, which means the worker completes more work (higher cost) and runs longer before it sleeps.
[autovacuum_vacuum_cost_limit](https://www.postgresql.org/docs/current/runtime-config-autovacuum.html#GUC-AUTOVACUUM-VACUUM-COST-LIMIT), which has a default value of 200. Each autovacuum thread is assigned a cost limit using this formula shown below:
```
individual thread’s cost_limit = autovacuum_vacuum_cost_limit / autovacuum_max_workers
```
* https://blog.sentry.io/transaction-id-wraparound-in-postgres/

Parametr has a default value of 200. This parameter is used when VACUUM is run manually from psql. Try running `VACUUM VERBOSE trips;` from psql. The `VERBOSE` option shows more information about what’s happening.
Change the value of `vacuum_cost_limit` to 2000 (ten times increase). Vacuum now completes ten times the amount of work before stopping. This is a change to try if your Autovacuum jobs are not cleaning up dead tuples at a fast enough rate. This parameter can be changed without restarting PostgreSQL, so you can experiment with different values to see the effect.
 The corresponding `autovacuum_vacuum_cost_limit` for `vacuum_cost_limit` is for Autovacuum VACUUM jobs instead of manual ones.
You may also want to make global parameter changes. Try changing `autovacuum_vacuum_cost_limit` in your config file, which is a global change, then reloading the config file using `pg_ctl reload``

The cost of work done by an autovacuum thread is calculated using three parameters:
* [vacuum_cost_page_hit](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-VACUUM-COST-PAGE-HIT): this has a default value of 1
* [vacuum_cost_page_miss](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-VACUUM-COST-PAGE-MISS): this has a default value of 10
* [vacuum_cost_page_dirty](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-VACUUM-COST-PAGE-DIRTY): this has a default value of  20

parameters mean is this:
* When a vacuum thread finds the data page that it’s supposed to clean in the shared buffer, the cost is 1. 
* If the data page is not in the shared buffer, but the OS cache, the cost will be 10. 
* If the page has to be marked dirty because the vacuum thread had to delete dead rows, the cost will be 20.


`autovacuum_vacuum_cost_delay` controls the length of time Autovacuum is paused. A lower value means Autovacuum is paused for shorter periods of time. In the table, the value is reduced from 20ms to 2ms. In PostgreSQL 15, the default value for this parameter became 2ms, so this parameter change isn’t necessary on version 15 or newer.
* https://blog.sentry.io/transaction-id-wraparound-in-postgres/

####  configure individual tables.
```
ALTER TABLE <table_name> SET (autovacuum_vacuum_cost_limit = <large_value>)
ALTER TABLE <table_name> SET (autovacuum_vacuum_cost_delay = <lower_cost_delay>)
```

PostgreSQL will start autovacuum on a table when:
```
pg_stat_user_tables.n_dead_tup > (pg_class.reltuples x autovacuum_vacuum_scale_factor)  + autovacuum_vacuum_threshold
```


NOTE:For larger installations (that is, thousands of workloads), we recommend that you customize the settings as follows on individual tables to ensure optimal performance for data access:
* The scale factor should be set to zero for both vacuum and analyze auto-vacuum settings.
* The threshold should be set to 1000 for both the vacuum and analyze threshold settings.

```
ALTER TABLE ebk.tab1 SET (autovacuum_vacuum_scale_factor = 0.0);
ALTER TABLE ebk.workload_cost SET (autovacuum_vacuum_threshold = 1000);
ALTER TABLE ebk.workload_cost SET (autovacuum_analyze_scale_factor = 0.0);
ALTER TABLE ebk.workload_cost SET (autovacuum_analyze_threshold = 1000);
```
#### Autovacum insert-only tables
* https://www.cybertec-postgresql.com/en/postgresql-autovacuum-insert-only-tables/

#### Autoanalyze
autoanalyze also uses two parameters that decide when autovacuum will also trigger an autoanalyze:
* autovacuum_analyze_threshold: this has a default value of 50
* autovacuum_analyze_scale_factor: this has a default value of 0.1

Modifying the autovacuum_analyze_threshold setting for a table.
```
ALTER TABLE <table_name> 
SET (autovacuum_analyze_threshold = <threshold rows>)
```

#### Manual analyze
* https://www.postgresql.org/docs/current/sql-analyze.html
ANALYZE requires only a read lock on the target table, so it can run in parallel with other activity on the table.
```
ANALYZE [ VERBOSE ] [ table_name [ ( column_name [, ...] ) ] ]
```
```
ANALYZE [ ( option [, ...] ) ] [ table_and_columns [, ...] ]

where option can be one of:

    VERBOSE [ boolean ]
    SKIP_LOCKED [ boolean ]
    BUFFER_USAGE_LIMIT size

and table_and_columns is:

    table_name [ ( column_name [, ...] ) ]
```
Example
* `ANALYZE users;` collects statistics for users table.
* `ANALYZE VERBOSE users;` does exactly the same plus prints progress messages.
* `ANALYZE users (id, display_name);` collects statistics for id and display_name columns of users table.
* `ANALYZE``; collects statistics for all table in the current database.

Note that, in PostgreSQL, `ANALYZE` command **doesn't read or update indexes**. It deals only with table/column contents. It also doesn't block the table - other queries may read from the table while `ANALYZE` is running.



#### SKIP_LOCKED
* https://paquier.xyz/postgresql-2/postgres-12-vacuum-skip-locked/
Specifies that ANALYZE should not wait for any conflicting locks to be released when beginning work on a relation: if a relation cannot be locked immediately without waiting, the relation is skipped.

```
ANALYZE SKIP_LOCKED user;
```



### Turn off autovacume for table
```
CREATE TABLE vac( id integer, s char(100) ) 
WITH (autovacuum_enabled = off);
```

Python
```
def vacuum(self):
    old_isolation_level = self.conn.isolation_level
    self.conn.set_isolation_level(0)
    query = "VACUUM FULL"
    self._doQuery(query)
    self.conn.set_isolation_level(old_isolation_level)
```
Java
```
final Statement st2 = connection.createStatement();
st2.executeUpdate("VACUUM FULL ANALYZE VERBOSE");
st2.close();
```


### Tunning long running autovacum on big table
Domyślnie autovacuum odpala się, gdy liczba „martwych” wierszy przekroczy:
```
autovacuum_vacuum_threshold + autovacuum_vacuum_scale_factor * row_count
```
1. Możesz na poziomie tabeli obniżyć oba te parametry:
```
SELECT
  split_part(opt, '=', 1) AS parameter,
  split_part(opt, '=', 2) AS value
FROM pg_catalog.pg_class c
  JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
  CROSS JOIN unnest(coalesce(c.reloptions, ARRAY[]::text[])) AS t(opt)
WHERE n.nspname = 'public'        -- your schema
  AND c.relname  = 'your_table';  

ALTER TABLE big_schema.big_table
  SET (
    autovacuum_vacuum_threshold    = 100,    -- zamiast np. 50
    autovacuum_vacuum_scale_factor = 0.01,   -- 1% zamiast domyślnych 20%
    autovacuum_analyze_threshold    = 50,
    autovacuum_analyze_scale_factor = 0.005
  );
```
  * Dzięki temu vacuum uruchomi się znacznie wcześniej, zanim martwych wierszy będzie za dużo.

2. Zwiększ zasoby przypisywane do vacuuma

Jeżeli vacuum i tak długo trwa, warto dać mu więcej pamięci i mniejsze opóźnienia kosztowe:
```
# w postgresql.conf (globalnie)
maintenance_work_mem        = 1GB      # większa pamięć na operacje vacuum
vacuum_cost_limit           = 2000     # więcej operacji na raz
vacuum_cost_delay           = 0        # bez celowych opóźnień
```
  * Upewnij się jednak, że serwer ma wolne zasoby, bo to zwiększy zużycie RAM i I/O.

3. Skróć okno między kolejnymi autovacuumami

Jeśli autovacuum odpada zbyt wcześnie (bo autovacuum_naptime = 1min), a masz bardzo dynamiczne wstawianie/usuwanie:
  * Krótsze przerwy i więcej workerów = szybsze reagowanie.

4. Rozważ partycjonowanie lub manualne vacuumy

Jeśli tabela jest olbrzymia, rozbij ją na partycje (np. po dacie). Autovacuum operuje wtedy na mniejszych kawałkach:
```
-- przykład prostego range partitioningu
CREATE TABLE big_table_y2025 PARTITION OF big_table
  FOR VALUES FROM ('2025-01-01') TO ('2026-01-01');
```
Albo uruchamiaj manualnie:
```
VACUUM (VERBOSE, ANALYZE) big_schema.big_table;
```
poza godzinami szczytu – to da Ci pełną kontrolę i możesz monitorować postęp w pg_stat_progress_vacuum.

5. Monitoruj efekty
  * pg_stat_progress_vacuum – zobaczysz aktualny postęp bloków:
```
SELECT phase, heap_blks_total, heap_blks_scanned
FROM pg_stat_progress_vacuum WHERE relid = 'big_schema.big_table'::regclass;
```
  * Logi autovacuum – włącz w `postgresql.conf`:
```
log_autovacuum_min_duration = 0
```
i analizuj, jak długo trwa, ile bloków usuwa itd.


#### Autovacuum_work_mem
`Autovacuum_work_mem` is the chunk of memory reserved for each autovacuum worker process. The default value of `autovacuum_work_mem` is set to −1. This setting means that the `maintenance_work_mem` should be used instead of `autovacuum_work_mem`.

* `maintenance_work_mem` - limit pamięci dla wszystkich operacji utrzymaniowych, uruchamianych ręcznie (VACUUM, CREATE INDEX, REINDEX, CLUSTER, ALTER TABLE …). Zakłada się, że DBA świadomie uruchamia te operacje i zwykle robi to rzadziej, ale intensywniej → dlatego można im dać więcej pamięci.

* `autovacuum_work_mem` - Autovacuum działa automatycznie, w tle, równolegle i potrafi uruchomić wiele procesów jednocześnie (autovacuum_max_workers) dlatego potrzbuje wydzielonego parametru. Gdyby autovacuum używał zawsze pełnego maintenance_work_mem, to przy kilku workerach mogłoby zająć gigantyczne ilości RAM i wyssać zasoby serwera.Dlatego PostgreSQL pozwala osobno ograniczyć pamięć dla autovacuum, a w razie potrzeby zostawić domyślne -1 → wtedy korzysta z maintenance_work_mem.

Dwa parametry istnieją, żeby odseparować koszty pamięciowe autovacuum (ciągłego, wielosesyjnego) od ciężkich manualnych operacji utrzymaniowych.

Dzięki temu można ustawić np.:
```
maintenance_work_mem = 1GB
autovacuum_work_mem  = 128MB
```

* Ręczny VACUUM/CREATE INDEX będzie szybki (duży bufor),
* Autovacuum nie zaleje RAM, gdy odpali 5 workerów równocześnie.