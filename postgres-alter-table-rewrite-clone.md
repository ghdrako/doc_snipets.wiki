* https://dev.to/mongodb/alter-table-add-column-2nlp
#### Table rewrite - jak zweryfikowac czy alter spowoduje prepisanie tabeli czy nie
Every table in Postgres is mapped to one or more physical files in the Postgres data directory. We can see the file for the table with the pg_relation_filenode function. If the output changes, we know that it has been rewritten.

```
greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495135
greg=> alter table gregtest add monkeys bigint;
ALTER TABLE

greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495135
```
Access Exclusive lock isneeded, but a rewrite did not happen
```
greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495135

greg=> alter table gregtest add foobar4 bigint default random(1,10);
ALTER TABLE

greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495140
```
Per the documentation, a non-static default will force a rewrite.

changing from an int to a bigint always requires a rewrite
```
greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495140
greg=> alter table gregtest alter column bid type bigint;
ALTER TABLE

greg=> select pg_relation_filenode('gregtest');
 pg_relation_filenode
----------------------
              1495144
```

There are a few other operations that can cause a full table rewrite, but they are mostly things you probably will not encounter very often:
* VACUUM FULL
* CLUSTER
* REFRESH MATERIALIZED VIEW
* Changing a table from LOGGED to UNLOGGED, or vice-versa.

#### Fast ALTER TABLE
```
-- Adding a nullable column with no default is fast
ALTER TABLE large_table ADD COLUMN new_column VARCHAR(255);

-- Dropping a column is fast (doesn't immediately reclaim space)
ALTER TABLE large_table DROP COLUMN unused_column;

-- Renaming a column or table is fast
ALTER TABLE large_table RENAME COLUMN old_name TO new_name;
```
These operations are fast because:
* Adding nullable columns only updates the system catalog, not the table data
* Dropping columns marks them as invisible without physically removing data
* Renames only change metadata


#### Monitoring ALTER Progress
* Using pg_stat_progress_alter_table (PostgreSQL 13+)
```
Monitoring ALTER Progress
Using pg_stat_progress_alter_table (PostgreSQL 13+)
```
-- Monitor ALTER TABLE progress
SELECT
    pid,
    datname,
    relid::regclass AS table_name,
    command,
    phase,
    blocks_total,
    blocks_done,
    tuples_total,
    tuples_done,
    round(100.0 * blocks_done / nullif(blocks_total, 0), 2) AS "% complete"
FROM pg_stat_progress_alter_table;
```

