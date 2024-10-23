A view is updatable when it meets the following conditions:

* First, the defining query of the view must have exactly one entry in the FROM clause, which can be a table or another updatable view.
* Second, the defining query must not contain one of the following clauses at the top level:
  * [GROUP BY]
  * [HAVING]
  * [LIMIT]
  * [OFFSET FETCH]
  * [DISTINCT]
  * [WITH]
  * [UNION]
  * [INTERSECT]
  * [EXCEPT]
* Third, the selection list of the defining query must not contain any:
  * [Window functions]
  * [Set-returning function]
  * [Aggregate functions]

An updatable view may contain both updatable and non-updatable columns. If you attempt to modify a non-updatable column, PostgreSQL will raise an error.

