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

