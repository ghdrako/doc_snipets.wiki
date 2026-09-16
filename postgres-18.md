---
tags:
  - database
  - postgres
---

# Postgres 18

* https://postgrespro.com/blog/pgsql/5971431

* https://github.com/ghdrako/doc_snipets/wiki/postgres-uuidv7-postgres-18


##### Parallel COPY from file to table
```
COPY your_table FROM '/path/to/yourfile.csv' WITH (FORMAT csv, PARALLEL workers); --workers - number of workers
COPY your_table FROM '/path/to/yourfile.csv' WITH (FORMAT csv, PARALLEL 4);
```
##### Logical replication gets full DDL support

##### pg_overexplain

##### asynchronous io
