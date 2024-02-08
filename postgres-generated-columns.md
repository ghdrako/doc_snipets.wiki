* https://www.postgresql.org/docs/12/ddl-generated-columns.html

#### Differences between a column with a default and a generated column.
default | generated column
------- | ----------------
evaluated once when the row is first inserted if no other value was provided | a generated column is updated whenever the row changes and cannot be overridden
 may not refer to other columns of the table | a generation expression would normally do so
can use volatile functions, for example random() or functions referring to the current time | volatile functions are not allowed
 