Query procesing
* Compilation - convert to logical plan
* Optimize the logical plan and convert it into an execution plan.
* Execute (interpret) the plan and return results.


PostgreSQL never performs updates in place. Instead, a new version of an item (e.g., a table row) is inserted and stored in a free space in the same or a newly allocated block, while the previous version is not overwritten immediately. A VACUUM operation removes them and consolidates the free space in a block when old versions are no longer needed forcurrently running transactions.

in general, new versions are inserted into different locations, and therefore all indexes on the table must be modified. To reduce this negative effect, PostgreSQL uses a technique that sometimes is referred to as HOT(heap-only tuples); an attempt is made to insert the new version into the same block.If the block has sufficient free space and the update does not involve modifying any indexed columns, then there is no need to modify any indexes.

PostgreSQL utilizes first commit wins stategy.

Referential integrity constraints in PostgreSQL are implemented using system triggers, so all observations regarding integrity constraints are applicable for triggers.




### Parameters
* https://www.crunchydata.com/blog/optimize-postgresql-server-performance
* https://pgtune.leopard.in.ua/#/   # calculate tunning settings for postgres
* https://sites.google.com/site/itmyshare/database-tips-and-examples/postgres/useful-sqls-to-check-contents-of-postgresql-shared_buffer
* http://www.fibrevillage.com/database/134-useful-sqls-to-check-contents-of-postgresql-shared-buffer
* https://www.postgresql.org/docs/current/runtime-config-resource.html
```
SHOW ALL ;
select * from pg_settings;
TABLE pg_settings ;
select * from pg_file_settings ;
TABLE pg_file_settings ;

select pg_size_bytes(setting) * 8192/1024/1024
   from pg_settings
   where name = 'shared_buffers';

select current_setting('block_size');

select p.*,case unit from pg_settings p where p.name in ('shared_buffers','wal_buffers','effective_cache_size','work_mem','maintenance_work_mem');

```
#### shared_buffers

PostgreSQL uses 'double buffering', meaning that PostgreSQL uses its own internal buffer as well as kernel buffered IO. In short, this means that data is stored in memory twice.

Generally speaking, the value for ``shared_buffers`` should be **roughly 25% of the total system RAM for a dedicated DB server**. The value for ``shared_buffers`` should never be set to reserve all of the system RAM for PostgreSQL. A value over 25% of the system RAM can be useful if, for example, it is set such that the entire database working set of data can fit in cache, as this would greatly reduce the amount of time reading from disk.

#### wal_buffers

Write-Ahead Logging (WAL) is a standard method for ensuring integrity of data. Much like in the shared_buffers setting, PostgreSQL writes WAL records into buffers and then these buffers are flushed to disk.

The default size of the buffer is set by the  [wal_buffers](https://www.postgresql.org/docs/current/runtime-config-wal.html#GUC-WAL-BUFFERS) setting- initially at 16MB. If the system being tuned has a large number of concurrent connections, then a higher value for  wal_buffers can provide better performance.

#### effective_cache_size

The effective_cache_size value provides a 'rough estimate' of the number of how much memory is available for disk caching by the operating system and within the database itself, after taking into account what's used by the OS itself and other applications.

This value is used only by the PostgreSQL query planner to figure out whether plans it's considering would be expected to fit in RAM or not. As such, it's a bit of a fuzzy number to define for general use cases.

A conservative value for  effective_cache_size  would be 1/2 of the total memory available on the system. Most commonly, the value is set to 75% of the total system memory on a dedicated DB server, but can vary depending on the specific discrete needs on a particular server workload.

If the value for effective_cache_size  is too low, then the query planner may decide not to use some indexes, even if they would help greatly increase query speed.

#### work_mem

The value of [work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-WORK-MEM) is used for complex sort operations, and defines the maximum amount of memory to be used for intermediate results, such as hash tables, and for sorting.

Important to ensure that the  work_mem  value is not set too high - because the system will try to allocate  ``work_mem``  several times over for each concurrent sort operation.

Because of this important caveat, it's ideal to set the global value for  work_mem at a relatively low value, and then alter any specific queries themselves to use a higher  work_mem  value:
```
SET LOCAL work_mem = '256MB';
SELECT * FROM db ORDER BY LOWER(name);
```
#### maintenance_work_mem

While  work_mem  specifies how much memory is used for complex sort operations, [maintenance_work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM)  specifies how much memory is used for routine maintenance tasks, such as VACUUM, CREATE INDEX, and similar.

Unlike  work_mem, however, only one of these maintenance operations can be executed at a time by a database session. As a result, most systems do not have many of these processes running concurrently, so it's typically safe to set this value much larger than work_mem, as the larger amounts of available memory could improve the performance of vacuuming and database dump restores.

The default value for  maintenance_work_mem  is 64MB.




### Query plan

explain (analyze) select * from users where customer_id < 'ID_HERE'::uuid

When you run ANALYZE what that's doing behind the scenes is computing stats about the distribution of data in your tables. One of those stats is called histogram_bounds, which is range of equally spaced buckets that ANALYZE built after randomly sampling the table. 

what's in that histogram via the [pg_stats table](https://www.postgresql.org/docs/9.3/view-pg-stats.html)

SELECT array_length(histogram_bounds, 1) histogram_size,
       tablename, 
	   attname, 
	   histogram_bounds
FROM pg_stats WHERE tablename = 'users';

analyze users;


### Unlogged table
An **UNLOGGED** table can be created with less I/O because it does not write WAL. It is better than a temporary table because it doesn't disappear if you disconnect and then reconnect. If you are choosing to use an unlogged table, then you are telling PostgreSQL that you are able to recreate the contents of that table in the (unlikely) event of a crash. Because you lose its contents after a crash.
```
CREATE UNLOGGED TABLE dup_cust AS

SELECT *
FROM ...
```
### Lock table
to prevent any INSERT, UPDATE, or DELETE operations
```
LOCK TABLE new_cust IN SHARE ROW EXCLUSIVE MODE;
```

### Row identity
In Postgres  we use hidden column named ``ctid``. It denotes the physical location of the row you are observing – for example, duplicate rows will all have different ctid values. 

We can use to remove duplicates:
```
BEGIN;
LOCK TABLE new_cust IN SHARE ROW EXCLUSIVE MODE;

CREATE TEMPORARY TABLE dups_cust AS
SELECT customerid, min(ctid) AS min_ctid
FROM new_cust
GROUP BY customerid
HAVING count(*) > 1;

DELETE FROM new_cust
USING dups_cust
WHERE new_cust.customerid = dups_cust.customerid
AND new_cust.ctid != dups_cust.min_ctid;

COMMIT;

VACUUM new_cust;
```

The ``BEGIN`` and ``COMMIT`` commands wrap the ``LOCK`` and ``DELETE`` commands into a single transaction, which is required. Otherwise, the lock will be released immediately after being taken.

Another reason to use a single transaction is that we can always roll back if anything goes wrong

