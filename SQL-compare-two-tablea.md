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