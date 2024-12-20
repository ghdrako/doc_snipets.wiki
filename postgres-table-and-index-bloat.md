* https://github.com/ioguix/pgsql-bloat-estimation/blob/master/table/table_bloat.sql
* https://github.com/ioguix/pgsql-bloat-estimation/blob/master/btree/btree_bloat.sql
* https://github.com/reorg/pg_repack
* https://hakibenita.com/postgresql-unused-index-size

#### pgcompacttable
* https://github.com/dataegret/pgcompacttable
It works by reordering tuples from the end of a table towards the front of a table, which allows the table size to shrink.

#### reindex
* https://reorg.github.io/pg_repack/
* https://andyatkinson.com/blog/2021/09/28/pg-repack

In PostgreSQL 12, `REINDEX`` gained support for the `CONCURRENTLY`` option. This works similarly to how `pg_repack` does, but it’s native to PostgreSQL. By being native, it continues to receive improvements in newer versions.