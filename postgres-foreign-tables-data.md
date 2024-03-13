* https://www.postgresql.org/docs/current/ddl-foreign-data.html
* https://www.postgresql.org/docs/current/sql-createforeigntable.html
* https://wiki.postgresql.org/wiki/Foreign_data_wrappers
* https://github.com/ghdrako/doc_snipets/wiki/postgres-extension-postgres_fdw-file_fdw


List 
```
\detr
select * from information_schema.foreign_tables;
select table_name,table_type from information_schema.tables where table_type='FOREIGN TABLE' and table_schema='public';
```