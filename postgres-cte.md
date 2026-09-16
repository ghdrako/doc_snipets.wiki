---
tags:
  - database
  - postgres
---

# Postgres cte

    Queries combined into a cte behave as though they were in a repeatable read transaction block
    Changes made to table rows are not visible to other parts of the cte 
* https://www.depesz.com/2019/02/19/waiting-for-postgresql-12-allow-user-control-of-cte-materialization-and-change-the-default-behavior/
* https://www.postgresql.org/message-id/CAJ2%2BuGUYptunbADng2ywqq_pKuKSFS8aTpoLiLJz-9-qhWqcSw%40mail.gmail.com

#### MATERIALIZED and NOT MATERIALIZED
* Non-materialized is default in Postgres12 and later


If we want to perform a CTE that materializes a temporary resultset, we have to add the `materialized` keyword:
```
with posts_author_1 as materialized  (
  select p.* from posts p  inner join users u on p.author=u.pk  
   where username='enrico_pirozzi') 
select pk,title from posts_author_1;
```
 The query written here materializes a temporary resultset, as happened automatically in previous versions of PostgreSQL. If we write the query with the `NOT MATERIALIZE` option, PostgreSQL will not materialize any temporary resultset. Behavior like inline views  :
```
with posts_author_1 as not materialized  (
 select p.* from posts p  inner join users u on p.author=u.pk
  where username='enrico_pirozzi') 
 select pk,title from posts_author_1;
```

If we don’t specify any option, the default is `NOT MATERIALIZED`, and this could be a problem if we are migrating a database from a minor version to PostgreSQL 12. This is because the behavior of the query planner could change, and the performance could change too.


The `MATERIALIZED` keyword prevents the planner from inlining the CTE even when it is referenced only once. This approach is especially valuable when the CTE contains non-deterministic functions, when it is referenced multiple times in the outer query, or when we want to isolate the aggregation step from the optimizer's join reordering decisions. 




#### Move records
The query  deletes all the records from the t_posts table that have their category as 'Database' and, in the same transaction, inserts all the records deleted in the delete_posts table, as we can see here:

```
with del_posts as ( 
  delete from t_posts  
   where category in (select pk 
                        from categories 
                       where title ='Database Discussions') 
     returning *) 
   insert into delete_posts select * from del_posts;
```
SQL query that moves, in the same transaction, all the records that are present in the t_posts table to the inserted_posts table. This query will be as follows:
```
with ins_posts as ( 
  insert into inserted_posts select * from t_posts returning pk) 
 delete from t_posts where pk in (select pk from ins_posts);
```
#### Batch update
Only update those rows that actually have changed thanks to using a row comparatorin the update part of them CTE. Finally, note the usage of an anti-join in the insert part of them CTE in order to only insert data we didn’t have already.
```
with upd as 
 ( 
 update moma.artist 
 set (name, bio, nationality, gender, begin, "end", wiki_qid, ulan) 
 = (batch.name, batch.bio, batch.nationality, 
    batch.gender, batch.begin, batch."end", 
    batch.wiki_qid, batch.ulan) 
 from batch 
where batch.constituentid = artist.constituentid 
 and (artist.name, artist.bio, artist.nationality, 
      artist.gender, artist.begin, artist."end", 
      artist.wiki_qid, artist.ulan) 
 <> (batch.name, batch.bio, batch.nationality, 
 batch.gender, batch.begin, batch."end", 
 batch.wiki_qid, batch.ulan) 
 returning artist.constituentid 
 ), 
 ins as 
 ( 
 insert into moma.artist 
 select constituentid, name, bio, nationality, 
 gender, begin, "end", wiki_qid, ulan 
 from batch 
 where not exists 
 ( 
 select 1 
 from moma.artist 
 where artist.constituentid = batch.constituentid 
 ) 
 returning artist.constituentid 
 ) 
 select (select count(*) from upd) as updates, 
 (select count(*) from ins) as inserts;
```

#### Insert using cte
```
insert into geoname.neighbour 
 with n as ( 
 select isocode, 
 regexp_split_to_table(neighbours, ',') as neighbour 
 from raw.country 
 ) 
 select n.isocode, 
 country.isocode 
 from n 
 join geoname.country 
 on country.iso = n.neighbour;
```
