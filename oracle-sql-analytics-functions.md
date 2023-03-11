```
avg (<..>) over ()
avg (<..>) over (partition by <..>)
```
Within a ``partition``, it is possible to specify a ``window``. The window determines
which range of rows in the current partition are available to perform the function
upon. Analytic functions are always performed from the perspective of the current row.
Window sizes can be based on either a physical number of rows or a logical interval,
such as a numeric value or time.

Currently, there are three options to define the windowing clause. Oracle Database
21c introduced the groups window.
* rows specify the number of rows relative to the current row. This can be either forward or backward from the current row.
* range specifies the range of values relative to the current row. The number of rows depends on the value of the current row. The sort key must allow for addition or subtraction operations, like numeric, date, or interval data types.
* groups are where the data is divided based on the ordered values. Ties are part of the same group. 

The offset specified refers to the preceding or following group. Because the windowing clause relies on an ordered result set, **it is required to include an order by in the analytic clause**. The windowing clause defaults to ``range unbounded preceding and current row`` when an order by is present. 