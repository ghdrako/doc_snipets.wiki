Using to fill gap in data , especially in dates


ANSI Syntax:
```
SELECT select_expression FROM   table_reference   PARTITION BY (expr [, expr ]... )   RIGHT OUTER JOIN table_reference
--
SELECT select_expression FROM   table_reference   LEFT OUTER JOIN table_reference   PARTITION BY {expr [,expr ]...)
```
Note that FULL OUTER JOIN is not supported with a partitioned outer join. 

The partitioned outer join (10g) selects the partition key of the outer table even where there are no matching rows

```
SELECT
   d.DEPTNO,
   e.JOB,
   COUNT(e.EMPNO)
FROM
   EMP e
PARTITION BY
   (e.JOB)
RIGHT JOIN
   DEPT d
ON
   (e.DEPTNO=d.DEPTNO)
GROUP BY
   d.DEPTNO,
   e.JOB
ORDER BY
   d.DEPTNO,
   e.JOB;
```