#### Tunning
* https://www.cybertec-postgresql.com/en/postgresql-parallel-create-index-for-better-performance/

Most operations have to do some sorting or memory allocation of some kind. The administrative ones, such as the `CREATE INDEX` clause, don’t rely on the `work_mem` variable and use the `maintenance_work_mem` variable instead.

```
SET maintenance_work_mem = '40GB'; -- zwiekszenie pamięć dostępną do budowy indeksów, co przyspieszy operację i pozwoli uniknąć problemów z pamięcią.
--SET work_mem = '1GB'; -- więcej pamięci na operacje sortowania przy selectach - nie jest uzywana przy budowie indeksow
```
 PostgreSQL 11+ - build btree indexes in parallel, which can dramatically speed up the indexing of large tables.
```
 SHOW max_parallel_maintenance_workers;
```
As for every parallel operation, PostgreSQL will determine the number of workers based on table sizes. When indexing large tables, index creation 
can see drastic improvements.
#### Monitoring 
```
SELECT * FROM pg_stat_progress_create_index;
```