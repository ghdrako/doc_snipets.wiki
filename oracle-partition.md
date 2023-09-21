### Partitioning Method
* **Range Partitioning** - the data is distributed based on a range of values.
* **List Partitioning** The data distribution is defined by a discrete list of values. One or multiple columns can be used as partition key.
* **Auto-List Partitioning** - extends the capabilities of the list method by automatically defining new partitions for any new partition key values.
* **Hash Partitioning** - an internal hash algorithm is applied to the partitioning key to determine the partition.
* **Composite Partitioning** - combinations of two data distribution methods are used. First, the table is partitioned by data distribution method one and then each partition is further subdivided into subpartitions using the second data distribution method.
* **Multi-Column Range Partitioning** - an option for when the partitioning key is composed of several columns and subsequent columns define a higher level of granularity than the preceding ones.
* **Interval Partitioning** - extends the capabilities of the range method by automatically defining equi-partitioned ranges for any future partitions using an interval definition as part of the table metadata.
* **Reference Partitioning Partitions** - a table by leveraging an existing parent-child relationship. The primary key relationship is used to inherit the partitioning strategy of the parent table to its child table.
* **Virtual Column Based Partitioning** - allows the partitioning key to be an expression, using one or more existing columns of a table, and storing the expression as metadata only.
* **Interval Reference Partitioning** - an extension to reference partitioning that allows the use of interval partitioned tables as parent tables for reference partitioning.


#### Range partition
```
CREATE TABLE sales
  ( prod_id       NUMBER(6)
  , cust_id       NUMBER
  , time_id       DATE
  , channel_id    CHAR(1)
  , promo_id      NUMBER(6)
  , quantity_sold NUMBER(3)
  , amount_sold   NUMBER(10,2)
  )
 PARTITION BY RANGE (time_id)
 ( PARTITION sales_q1_2006 VALUES LESS THAN (TO_DATE('01-APR-2006','dd-MON-yyyy'))
    TABLESPACE tsa
 , PARTITION sales_q2_2006 VALUES LESS THAN (TO_DATE('01-JUL-2006','dd-MON-yyyy'))
    TABLESPACE tsb
 , PARTITION sales_q3_2006 VALUES LESS THAN (TO_DATE('01-OCT-2006','dd-MON-yyyy'))
    TABLESPACE tsc
 , PARTITION sales_q4_2006 VALUES LESS THAN (TO_DATE('01-JAN-2007','dd-MON-yyyy'))
    TABLESPACE tsd
 );
ENABLE ROW MOVEMENT
```




### Index
```
CREATE INDEX amount_sold_ix ON sales(amount_sold)
   GLOBAL PARTITION BY RANGE(sale_month)
      ( PARTITION p_100 VALUES LESS THAN (100)
      , PARTITION p_1000 VALUES LESS THAN (1000)
      , PARTITION p_10000 VALUES LESS THAN (10000)
      , PARTITION p_100000 VALUES LESS THAN (100000)
      , PARTITION p_1000000 VALUES LESS THAN (1000000)
      , PARTITION p_greater_than_1000000 VALUES LESS THAN (maxvalue)
      );
```


```
CREATE INDEX loc_dept_ix ON departments_hash(department_id) LOCAL;
```