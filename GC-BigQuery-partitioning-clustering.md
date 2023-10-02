### Partitioning

Column type:
* Time unit (TIMESTAMP,DATE,DATETIME) included  time of ingetion (data zaladowania danych)
* Integer

```
CREATE TABLE <name>
PARTITION BY <column_name to partition>
AS
SELECT ...,<column_name to partition>,...
FROM <table>
```
In type DATE default partitioning is DAY. Other option is Weekly,Monthly itd

### Clustering
* Text column can be use to clustering but not partitioning
* Can be used to multiple columns
* only if table or partition is lerger then 1GB
