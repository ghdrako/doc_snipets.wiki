
    Queries combined into a cte behave as though they were in a repeatable read transaction block
    Changes made to table rows are not visible to other parts of the cte 
* https://www.depesz.com/2019/02/19/waiting-for-postgresql-12-allow-user-control-of-cte-materialization-and-change-the-default-behavior/
* https://www.postgresql.org/message-id/CAJ2%2BuGUYptunbADng2ywqq_pKuKSFS8aTpoLiLJz-9-qhWqcSw%40mail.gmail.com

### MATERIALIZED and NOT MATERIALIZED
If we want to perform a CTE that materializes a temporary resultset, we have to add the materialized keyword:
```
with posts_author_1 as materialized  (
  select p.* from posts p  inner join users u on p.author=u.pk  
   where username='enrico_pirozzi') 
select pk,title from posts_author_1;
```
 The query written here materializes a temporary resultset, as happened automatically in previous versions of PostgreSQL. If we write the query with the NOT MATERIALIZE option, PostgreSQL will not materialize any temporary resultset:
```
with posts_author_1 as not materialized  (
 select p.* from posts p  inner join users u on p.author=u.pk
  where username='enrico_pirozzi') 
 select pk,title from posts_author_1;
```