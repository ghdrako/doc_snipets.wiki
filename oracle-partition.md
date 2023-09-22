* https://docs.oracle.com/en/database/oracle/oracle-database/23/vldbg/partition-create-tables-indexes.html#GUID-0CAB4231-E7DB-4245-9C43-C9CA352EC298

### Dictionary views
```
select * from user_tab_partitions;
select * from user_tab_subpartitions;
```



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

#### List-Partitioned Table With a Default Partition
```
CREATE TABLE sales_by_region (item# INTEGER, qty INTEGER, 
             store_name VARCHAR(30), state_code VARCHAR(2),
             sale_date DATE)
     STORAGE(INITIAL 10K NEXT 20K) TABLESPACE tbs5 
     PARTITION BY LIST (state_code) 
     (
     PARTITION region_east
        VALUES ('MA','NY','CT','NH','ME','MD','VA','PA','NJ')
        STORAGE (INITIAL 8M) 
        TABLESPACE tbs8,
     PARTITION region_west
        VALUES ('CA','AZ','NM','OR','WA','UT','NV','CO')
        NOLOGGING,
     PARTITION region_south
        VALUES ('TX','KY','TN','LA','MS','AR','AL','GA'),
     PARTITION region_central 
        VALUES ('OH','ND','SD','MO','IL','MI','IA'),
     PARTITION region_null
        VALUES (NULL),
     PARTITION region_unknown
        VALUES (DEFAULT)
     );
```
#### Automatic List-Partitioned Table 
```
CREATE TABLE sales_auto_list
(
   salesman_id   NUMBER(5),
   salesman_name VARCHAR2(30),
   sales_state   VARCHAR2(20),
   sales_amount  NUMBER(10),
   sales_date    DATE
)
  PARTITION BY LIST (sales_state) AUTOMATIC
 (PARTITION P_CAL VALUES ('CALIFORNIA')
);
```

You can check the AUTOLIST column of the *_PART_TABLES view to determine whether a table is automatic list-partitioned. 


#### DEFAULT partition
DEFAULT partition must be the last partition. It handle either null value.


#### Virtual Column-Based Partitioning
```
CREATE TABLE sales
  ( prod_id       NUMBER(6) NOT NULL
  , cust_id       NUMBER NOT NULL
  , time_id       DATE NOT NULL
  , channel_id    CHAR(1) NOT NULL
  , promo_id      NUMBER(6) NOT NULL
  , quantity_sold NUMBER(3) NOT NULL
  , amount_sold   NUMBER(10,2) NOT NULL
  , total_amount AS (quantity_sold * amount_sold)
  )
 PARTITION BY RANGE (time_id) INTERVAL (NUMTOYMINTERVAL(1,'MONTH'))
 SUBPARTITION BY RANGE(total_amount)
 SUBPARTITION TEMPLATE
   ( SUBPARTITION p_small VALUES LESS THAN (1000)
   , SUBPARTITION p_medium VALUES LESS THAN (5000)
   , SUBPARTITION p_large VALUES LESS THAN (10000)
   , SUBPARTITION p_extreme VALUES LESS THAN (MAXVALUE)
   )
 (PARTITION sales_before_2007 VALUES LESS THAN
        (TO_DATE('01-JAN-2007','dd-MON-yyyy'))
)
ENABLE ROW MOVEMENT
PARALLEL NOLOGGING;
```

```
CREATE TABLE TBL(
  BILL_CYCLE_FULL_CODE_N VARCHAR2(20),
  YEAR_MON DATE INVISIBLE GENERATED ALWAYS AS (TO_DATE(SUBSTR(BILL_CYCLE_FULL_CODE_N,10,6),'YYYYMM'))
)
PARTITION BY RANGE(YEAR_MON)
INTERVAL (INTERVAL '1' MONTH)
(PARTITION BEFORE_2019 VALUES LESS THAN(DATE '2019-01-01'))
```
``YEAR_MON`` is virtual column used to partitioning


#### Table Compression with Partitioned Tables 
```
CREATE TABLE costs_demo (
   prod_id     NUMBER(6),    time_id     DATE, 
   unit_cost   NUMBER(10,2), unit_price  NUMBER(10,2))
PARTITION BY RANGE (time_id)
   (PARTITION costs_old 
       VALUES LESS THAN (TO_DATE('01-JAN-2003', 'DD-MON-YYYY')) COMPRESS,
    PARTITION costs_q1_2003 
       VALUES LESS THAN (TO_DATE('01-APR-2003', 'DD-MON-YYYY')),
    PARTITION costs_q2_2003
       VALUES LESS THAN (TO_DATE('01-JUN-2003', 'DD-MON-YYYY')),
    PARTITION costs_recent VALUES LESS THAN (MAXVALUE));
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

#### Partial Indexes for Partitioned Tables
* https://docs.oracle.com/database/121/VLDBG/GUID-256BA7EE-BF49-42DE-9B38-CD2480A73129.htm#VLDBG14102
* https://dba.stackexchange.com/questions/217266/partial-local-index-on-partitioned-oracle-table


* Global
```
CREATE INDEX ORDERS_ORDER_TOTAL_GIDX ON ORDERS (ORDER_TOTAL)
   GLOBAL INDEXING PARTIAL;
```
The ``ORDERS_ORDER_TOTAL_GIDX`` index is created to index only those partitions that have ``INDEXING ON``, and excludes the remaining partitions.

* Local
```
CREATE INDEX loc_dept_ix ON departments_hash(department_id) LOCAL;
```

* Partial
Note !! Even with the partition indexing settings in place, by default indexes are created as ``INDEXING FULL``, so the partition setting are ignored.

1. Change default attribute of table to disable automatic creation of indexes on partitions:
```
alter table mytab modify default attributes indexing off;
```
It sets the table's default indexing to off. No existing index will be affected. It relates to partial indexes only and every new local index with "PARTIAL INDEXING" will not be created on the local partitions.
2. Create the index with INDEXING PARTIAL:
```
create index mylocal_partidx on mytab(accountid) local indexing partial;
```
Since index is partial and default attribute on table is NO, no local partitions are created.
3. Create required index partitions by simply swith indexing on for selected partitions. Each command creates the partial marked indexes on the partition:
```
alter table mytab modify partition P100 indexing ON;
alter table mytab modify partition P101 indexing ON;
alter table ...
```
Now, you have only the relevant n partitions indexed. All indexes not marked partial are fully created.


If partition is composite you mast set every subpartition individually:
```
 ALTER TABLE MODIFY SUBPARTITION INDEXING [ON|OFF] 
```


To drop unwanted partitions:
```
alter table mytab modify partition P001 indexing OFF;
```

### subpartition
```
CREATE TABLE TEST
(
  PART CHAR(1 BYTE) 
, SPART VARCHAR2(2 BYTE) 
, DATA_DANYCH DATE 
, ACT_TYP_IDN_CDE CHAR(4 BYTE) NOT NULL 
, ACT_TYP_DES_TXT CHAR(30 BYTE) NOT NULL 
, LST_UPD_DTE DATE NOT NULL 
, LST_UPD_TME CHAR(8 BYTE) NOT NULL 
, LST_UPD_UID CHAR(8 BYTE) NOT NULL 
, LST_UPD_NBR NUMBER(5, 0) NOT NULL 
) 
PARTITION BY RANGE (PART) 
SUBPARTITION BY LIST (SPART) 
(
  PARTITION TGEN003_C VALUES LESS THAN ('D') TABLESPACE POHIO  -- dzienne trzymane 7 dni
  (
    SUBPARTITION TGEN003_C1 VALUES ('1') TABLESPACE POHIO  
  , SUBPARTITION TGEN003_C2 VALUES ('2') TABLESPACE POHIO 
  , SUBPARTITION TGEN003_C3 VALUES ('3') TABLESPACE POHIO 
  , SUBPARTITION TGEN003_C4 VALUES ('4') TABLESPACE POHIO 
  , SUBPARTITION TGEN003_C5 VALUES ('5') TABLESPACE POHIO 
  , SUBPARTITION TGEN003_C6 VALUES ('6') TABLESPACE POHIO 
  , SUBPARTITION TGEN003_C7 VALUES ('7') TABLESPACE POHIO 
  )  
, PARTITION TGEN003_I VALUES LESS THAN ('J') TABLESPACE POHIO_INIT -- inicjalne
  (
    SUBPARTITION SYS_SUBP988 VALUES (DEFAULT) TABLESPACE POHIO_INIT   
  )  
);
```

#### Select from subpartition
```
SELECT * FROM EMPL SUBPARTITION(P10JOBA);
```

#### Drop prtition
```
alter table t drop partition <partition name>;
```