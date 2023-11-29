```
select * from user_indexes where table_name='PTLF_EPS'
select * from user_indexes where  status='INVALID'
```


You can only have one active index on a given column list at a time. So you can't create new (visible) single column indexes on either of these columns. But you can include these columns in multi-column indexes.

Note that the column list has to exactly match an existing index. You can create indexes on the same columns in a different order. For example, you can create both of these indexes:
```
create index qz_o_cust_ord_i on qz_orders ( customer_id, order_id );
create index qz_o_ord_cust_i on qz_orders ( order_id, customer_id );
```
12c relaxed this restriction. You can create many indexes on the same column list, provided that:
•Only one is visible
•All the indexes have different unique, bitmap, reverse or partitioning properties

The implicit index created for primary keys is unique. So from 12.1 up you could create the index in choice 2, provided you make it invisible:
```
create table qz_orders (
  order_id       integer not null primary key,
  customer_id    integer not null,
  order_datetime date not null
);

create index qz_order_i on qz_orders ( order_id ) invisible;

select index_name, uniqueness, visibility
from   user_indexes
where  table_name = 'QZ_ORDERS';

INDEX_NAME     UNIQUENESS   VISIBILITY   
QZ_ORDER_I     NONUNIQUE    INVISIBLE    
SYS_C0019368   UNIQUE       VISIBLE 
```


#### Oracle 11g feature: invisible index 

create invisible index : 
```
SQL > create index tst_invisble_idx on Employee(emp_name) invisible;
```
you can alter index to visible : 
```
SQL > alter index tst_invisble_idx visible;
```
you can alter index to invisible again : 
```
SQL > alter index tst_invisble_idx invisible;
```
to make all indexes invisible to the optimizer for users : 
```
SQL> alter system set optimizer_user_invisible_indexes=true;
```
to show index invisible status : 
```
SQL>    show paramter invisible;
```

### Uzycia indexow
```
-- lista uzyc indeksów z planów wykonan zapytan

select 
     d.object_name, 
     d.operation, 
     d.options, 
     count(1) 
  from 
     dba_hist_sql_plan d, 
     dba_hist_sqlstat h 
  where 
     d.object_owner <> 'SYS' 
  and 
     d.operation like '%INDEX%' 
  and 
     d.sql_id = h.sql_id 
  group by 
     d.object_name, 
     d.operation, 
     d.options 
  order by 
    1,2,3; 
```



### Monitoring
```
 alter index employees_idx1 monitoring usage; 
 select index_name,monitoring,used from v$object_usage;
 INDEX_NAME                     MONITORING            USED 
-------------------            ------------------    ----------- 
EMPLOYEES_IDX1                 YES                   YES 
 alter index employees_idx1 nomonitoring  usage; 
```