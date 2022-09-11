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

