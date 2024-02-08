* https://www.postgresql.org/docs/current/ddl-generated-columns.html
#### Differences between a column with a default and a generated column.
default | generated column
------- | ----------------
evaluated once when the row is first inserted if no other value was provided | a generated column is updated whenever the row changes and cannot be overridden
 may not refer to other columns of the table | a generation expression would normally do so
can use volatile functions, for example random() or functions referring to the current time | volatile functions are not allowed

```
CREATE TABLE people (
    ...,
    height_cm numeric,
    height_in numeric GENERATED ALWAYS AS (height_cm / 2.54) STORED
);
```
 STORED is required to signify that the column will be computed on write and will be stored on disk. 