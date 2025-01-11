https://www.postgresql.org/docs/current/functions-window.html Learn


#### Usefull statistic functions
Name | Description
---- | -------
`ROW_NUMBER` | Number the current row within its partition starting from 1.
`DENSE_RANK` | Rank the current row within its partition without gaps. Could also be used just as easily as RANK(), but it is defined as the rank of values, not the rank of rows.
`RANK` | Rank the current row within its partition with gaps. Is defined as the rank of rows, not the rank of values. For example, if the first two rows have a tie, the third row will get 3 from the RANK() function
`LAG` | Return a value evaluated at the row that is at a specified physical offset row before the current row within the partition.
`LEAD` | Return a value evaluated at the row that is offset rows after the current row within the partition.
`NTILE` | Divide rows in a partition as equally as possible and assign each row an integer starting from 1 to theargument value.

```
SELECT ...
agregation OVER (PARTITION BY <columnes>) 
FROM <liste_tables> 
WHERE <predicats> 
```

```
ROW_NUMBER() OVER(
  PARTITION BY column_1, column_2 -- This states how you want to split your data into windows. It can be split according to one or more columns.
                                  -- This is optional. If excluded, the window is the entire table.
  ORDER BY column_3, column_4     -- This states how each window should be sorted before the function is applied.
                                  -- This is optional in MySQL, PostgreSQL, and SQLite. It is required in Oracle and SQL Server.
)
```


* Use `FIRST_VALUE` and `LAST_VALUE` to return the first and last rows of a window, respectively
* Use `NTH_VALUE` to return a specific rank number within each window. SQL Server does not support `NTH_VALUE`. The second parameter in `NTH_VALUE(name, 2)` is what specifies the second value in the window. This can be any positive integer.

##### Example Return the First Two Values in Each Group
```
SELECT * 
  FROM (
     SELECT gender, name, babies,
            ROW_NUMBER() OVER (PARTITION BY gender ORDER BY babies DESC) AS popularity
       FROM baby_names) AS popularity_table
      )
WHERE popularity IN (1,2);

```
```
SELECT * FROM employes ;
matricule | nom | service | salaire 
-----------+----------+-------------+----------
00000001 | Dupuis | Direction | 10000.00 
00000004 | Fantasio | Courrier | 4500.00 
00000006 | Prunelle | Publication | 4000.00 
00000020 | Lagaffe | Courrier | 3000.00 
00000040 | Lebrac | Publication | 3000.00 

-- suma w grupach
SELECT matricule, salaire, service, 
       SUM(salaire) OVER (PARTITION BY service) AS total_salaire_service 
FROM employes;

matricule | salaire | service | total_salaire_service 
-----------+----------+-------------+-----------------------
00000004 | 4500.00 | Courrier | 7500.00 
00000020 | 3000.00 | Courrier | 7500.00 
00000001 | 10000.00 | Direction | 10000.00
00000006 | 4000.00 | Publication | 7000.00 
00000040 | 3000.00 | Publication | 7000.00  

-- suma narastajaca
SELECT matricule, salaire, 
       SUM(salaire) OVER (ORDER BY matricule) 
FROM employes;
matricule | salaire | sum 
-----------+----------+----------
00000001 | 10000.00 | 10000.00 
00000004 | 4500.00 | 14500.00 
00000006 | 4000.00 | 18500.00 
00000020 | 3000.00 | 21500.00 
00000040 | 3000.00 | 24500.00 20
```
```
SELECT ...
<agregation> OVER (PARTITION BY <colonnes> ORDER BY <colonnes>) 
FROM <liste_tables> 
WHERE <predicats>
```

```
-- ranking populacji krajów w ramach kontynentów
SELECT continent, pays, population, 
rank() OVER (PARTITION BY continent ORDER BY population DESC) AS rang 
FROM population;
```
#### Window Frame
```
SELECT 
  {columns},
  {window_func} OVER (
    PARTITION BY {partition_key} 
    ORDER BY {order_key} 
    {rangeorrows} BETWEEN {frame_start} AND {frame_end}
  )
FROM 
  {table1};
```
* `{columns}` are the columns to retrieve from tables for the query, 
* `{window_func}` is the window function you want to use, 
* `{partition_key}` is the column or columns you want to partition on, 
* `{order_key}` is the column or columns you want to order by, 
* `{rangeorrows}` is either the `RANGE` keyword or the `ROWS` keyword, 
* `{frame_start}` is a keyword indicating where to start the window frame, 
* `{frame_end}` is a keyword indicating where to end the window frame, and 
* `{table1}` is the table or joined tables you want to pull data from.
*  {frame_start} and {frame_end} can be one of the following values:
    *  `UNBOUNDED PRECEDING`: A keyword that, when used for {frame_start}, refers to the first record of the partition.
    *  `{offset} PRECEDING`: A keyword referring to {offset} (an integer) rows or ranges before the current row.
    *  `CURRENT ROW`: Refers to the current row.
    *  `{offset} FOLLOWING`: A keyword referring to {offset} (an integer) rows or ranges after the current row.
    *  `UNBOUNDED FOLLOWING`: A keyword that, when used for {frame_end}, refers to the last record of the partition.