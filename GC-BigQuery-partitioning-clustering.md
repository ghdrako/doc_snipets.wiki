### Partitioning

Column type:
* Time unit (TIMESTAMP,DATE,DATETIME) included  time of ingetion (data zaladowania danych)
* Integer

#### Partition by date

```
CREATE TABLE <name>
PARTITION BY <column_name to partition>
AS
SELECT ...,<column_name to partition>,...
FROM <table>
```

#### Partition by integers
```
CREATE TABLE <name> (
id INT64,
fname STRING,
lname STRING,
level INT64)
PARTITION BY 
  RANGE_BUCKET(level,GENERATE_ARRAY(1,10,5))  -- generetae two partition first for level 1 -5 and second level 6-10 
OPTIONS (
  require_partition_filter = false
)  
```


In type DATE default partitioning is DAY. Other option is Weekly,Monthly itd

### Clustering
* Text column can be use to clustering but not partitioning
* Can be used to multiple columns
* only if table or partition is lerger then 1GB
