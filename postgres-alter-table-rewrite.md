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