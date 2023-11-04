window functions
* https://www.postgresql.org/docs/current/functions-window.html

Window functions create aggregates without flattening the data into a single row. However, they
replicate it for all the rows to which the grouping functions refer. 

```
select category, count(*) over (partition by category) from posts order by category;
```

