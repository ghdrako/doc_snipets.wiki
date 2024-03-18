A recursive query is made up of two parts: the base case and the recursive case. The base case is where we want to start our query. The recursive case is the “loop” that will continue to run until some endpoint is reached.
```
WITH RECURSIVE {name} AS (
  {base case}
  UNION
  {recursive case}
)
```



```
WITH cte_name ( column_name [,...n] )
AS
(
CTE_query_definition –- Anchor member is defined.
UNION ALL
CTE_query_definition –- Recursive member is defined referencing cte_name.
)
-- Statement using the CTE
SELECT * FROM cte_name
```
#### Example Oracle
arg2 jest rodzicem dziecka arg1 

w pierwszym zapytaniu wybieramy najwyzej w hierarchi ktory albo nie ma rodzica albo rodzic nie istnieje jako dziecko w tabeli

w drugim zapytaniu wybieramy takie rekordy dla ktorych przodkiem jest rekord/y z pierwszego zapytania
```
WITH    Ancestor(arg1, arg2) AS
        (
        SELECT  p.arg1, p.arg2
        FROM    parent p
        WHERE   arg2 NOT IN
        (
            SELECT  arg1
            FROM    parent
        )
        UNION ALL
        SELECT  p.arg1, a.arg2
        FROM    Ancestor a 
        JOIN    parent p
        ON      p.arg2 = a.arg1
        )
SELECT  *
FROM    Ancestor
```

Oracle only supports recursive CTE since 11g Release 2.

In earlier versions, use ``CONNECT BY`` clause:
```
SELECT  arg1, CONNECT_BY_ROOT arg2
FROM    parent
START WITH
        arg2 NOT IN
        (
        SELECT  arg1
        FROM    parent
        )
CONNECT BY
        arg2 = PRIOR arg1
```
#### Postgres recursion
Recursively return numbers and a string concatenation
```
WITH RECURSIVE x(n) AS (
    SELECT  1 AS n, 'a'::text AS dummy
    UNION ALL
    SELECT  n + 1, dummy || 'a'
    FROM    x
    WHERE   n < 5
)
SELECT
FROM    x;
 n | dummy
---+-------
 1 | a
 2 | aa
 3 | aaa
 4 | aaaa
 5 | aaaaa
(5 rows)
```
The SELECT statement before UNION ALL represents the **start/init condition of the recursion**. The part after contains **recursive call, and a condition to terminate.**

#### Postgres Graph Database
* https://www.dylanpaulus.com/posts/postgres-is-a-graph-database/
To store a graph in Postgres we only need to create two tables: nodes and edges. The nodes table will store information about each entity, while the edges table will store information about the relationships between entities.
```
CREATE TABLE nodes (
  id SERIAL PRIMARY KEY,
  data VARCHAR(255)
);
CREATE TABLE edges (
  previous_node INTEGER REFERENCES nodes(id),
  next_node INTEGER REFERENCES nodes(id),
  PRIMARY KEY (previous_node, next_node)
);

INSERT INTO nodes (data) VALUES ('Bob');
INSERT INTO nodes (data) VALUES ('Hank');
INSERT INTO nodes (data) VALUES ('Jeff');

INSERT INTO edges (previous_node, next_node) VALUES (1, 2);
INSERT INTO edges (previous_node, next_node) VALUES (1, 3);

INSERT INTO nodes (data) VALUES ('Sally');
INSERT INTO nodes (data) VALUES ('Sue');
INSERT INTO nodes (data) VALUES ('Sam');

INSERT INTO edges (previous_node, next_node) VALUES (2, 4);
INSERT INTO edges (previous_node, next_node) VALUES (3, 4);
INSERT INTO edges (previous_node, next_node) VALUES (4, 5);

Postgres has a built-in feature that allows us to query graph data without having to know exactly how many joins we need: [recursive queries](https://www.postgresql.org/docs/current/queries-with.html#QUERIES-WITH-RECURSIVE). Recursive queries allow us to traverse the graph starting from a specific node and following its edges until some determined endpoint.

Writing a recursive query to find all Bob’s friends and their friends we would write the following SQL:

WITH RECURSIVE friend_of_friend AS (
  SELECT edges.next_node
  FROM edges
  WHERE edges.previous_node = 1
  UNION
  SELECT edges.next_node
  FROM edges
  JOIN friend_of_friend ON edges.previous_node = friend_of_friend.next_node
)
SELECT nodes.data
FROM nodes
JOIN friend_of_friend ON nodes.id = friend_of_friend.next_node;
```
In our example we want to start our query with Bob’s friends, so we find the edges where Bob (id: 1) is the previous_node. Then in the recursive case we continually join the edges table to itself until we reach the end of Bob’s graph (eg. when we reach friend_of_friend.next_node = NULL). Finally outside our recursive query we bring it all together. We need to query the nodes that are associated with the edges from the recursive query so we can get each of Bob’s friends’ names.

#### Example PostgreSQL
```
SHOW search_path;
SET search_path = cte_rec;
SHOW search_path;

CREATE TABLE Employees
(
	EmployeeID smallint NOT NULL,
	FirstName varchar(30)  NOT NULL,
	LastName  varchar(40) NOT NULL,
	Title varchar(50) NOT NULL,
	DeptID smallint NOT NULL,
	ManagerID int NULL,
    CONSTRAINT PK_EmployeeID PRIMARY KEY (EmployeeID)
);

INSERT INTO Employees VALUES 
 (1, 'Ken', 'Sánchez', 'Chief Executive Officer',16,NULL)
,(273, 'Brian', 'Welcker', 'Vice President of Sales',3,1)
,(274, 'Stephen', 'Jiang', 'North American Sales Manager',3,273)
,(275, 'Michael', 'Blythe', 'Sales Representative',3,274)
,(276, 'Linda', 'Mitchell', 'Sales Representative',3,274)
,(285, 'Syed', 'Abbas', 'Pacific Sales Manager',3,273)
,(286, 'Lynn', 'Tsoflias', 'Sales Representative',3,285)
,(16,  'David','Bradley', 'Marketing Manager', 4, 273)
,(23,  'Mary', 'Gibson', 'Marketing Specialist', 4, 16);

select * from 

WITH RECURSIVE DirectReports (ManagerID, EmployeeID, Title,  Level)
AS
(
-- Anchor member definition
    SELECT e.ManagerID, e.EmployeeID, e.Title,0 AS Level
    FROM Employees AS e
    WHERE ManagerID IS NULL
    UNION ALL
-- Recursive member definition
    SELECT e.ManagerID, e.EmployeeID, e.Title,Level + 1
    FROM Employees AS e
    INNER JOIN DirectReports AS d
        ON e.ManagerID = d.EmployeeID
)
-- Statement that executes the CTE
SELECT ManagerID, EmployeeID, Title, Level
FROM DirectReports;
SET search_path ="$user", public
```
Explanation:
1. The recursive CTE, DirectReports, defines one anchor member and one recursive member.
The anchor member returns the base result set T0. This is the highest ranking employee in the company; that is, an employee who does not report to a manager.
Here is the result set returned by the anchor member:
```
ManagerID EmployeeID Title                         Level
--------- ---------- ----------------------------- ------
NULL      1          Chief Executive Officer        0
```
2. The recursive member returns the direct subordinate(s) of the employee in the anchor member result set. This is achieved by a join operation between the Employee table and the DirectReports CTE. It is this reference to the CTE itself that establishes the recursive invocation. Based on the employee in the CTE DirectReports as input (Ti), the join (MyEmployees.ManagerID = DirectReports.EmployeeID) returns as output (Ti+1), the employees who have (Ti) as their manager. Therefore, the first iteration of the recursive member returns this result set:
```
ManagerID EmployeeID Title                         Level
--------- ---------- ----------------------------- ------
1         273        Vice President of Sales       1
```
3. The recursive member is activated repeatedly. The second iteration of the recursive member uses the single-row result set in step 3 (containing EmployeeID 273) as the input value, and returns this result set:
```
ManagerID EmployeeID Title                         Level
--------- ---------- ----------------------------- ------
273       16         Marketing Manager             2
273       274        North American Sales Manager  2
273       285        Pacific Sales Manager         2
```
4. The third iteration of the recursive member uses the result set above as the input value, and returns this result set:
```
ManagerID EmployeeID Title                         Level
--------- ---------- ----------------------------- ------
16        23         Marketing Specialist          3
274       275        Sales Representative          3
274       276        Sales Representative          3
285       286        Sales Representative          3
```
The final result set returned by the running query is the union of all result sets generated by the anchor and recursive members. 

