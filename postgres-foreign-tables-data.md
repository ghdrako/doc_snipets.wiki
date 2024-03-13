* https://www.postgresql.org/docs/current/ddl-foreign-data.html
* https://www.postgresql.org/docs/current/sql-createforeigntable.html
List 
```
\detr
select * from information_schema.foreign_tables;
select table_name,table_type from information_schema.tables where table_type='FOREIGN TABLE' and table_schema='public';
```