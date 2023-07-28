https://github.com/gregw2hn/handy_sql_queries/blob/main/sql_diff.sql

https://github.com/sqlitebrowser/dbhub.io/blob/5c9e1ab1cfe0f59b25fb78a576c0cac429323cad/common/diff.go

https://www.sqlite.org/sqldiff.html

CHECKSUM


```
select * from (
    (
      select *
      from table1
      minus
      select *
      from table2
    )
    union all
    (
      select *
      from table2
      minus
      select *
      from table1
    )
  )
```
[reply](https://news.ycombinator.com/reply?id=36904796&goto=item%3Fid%3D36889656%2336904796)