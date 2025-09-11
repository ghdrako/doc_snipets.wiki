* https://www.postgresql.org/docs/current/ddl-system-columns.html
* https://www.postgresql.org/docs/current/transaction-iso.html
* https://www.highgo.ca/2024/04/19/a-deeper-look-inside-postgresql-visibility-check-mechanism/

With MVCC, reading from the database never has to wait. Writing to the DB doesn’t block reading, and reading doesn’t block writing.

MVCC system works is that each write creates a new version of a tuple (row). We therefore have what’s called _snapshot isolation_: each transaction has a point-in-time consistent view (or snapshot) of the data. Postgres uses timestamps and transaction IDs (XIDs) to enable the activity tracking that makes
enforcing these consistent views possible, that is, determine which tuples are visible from each transaction. A snapshot, which contains the earliest still-active transaction, the first as-yet-unassigned transaction, and the list of active transactions, is obtained by each transaction from the Transaction Manager. You can get a fresh snapshot via the function `pg_current_snapshot()`.




MVCC is implemented by creating multiple versions of individual 
transaction data with two virtual columns, `xmin` and `xmax`. `xmin` has the 
identity (transaction ID) of the inserting transaction for this row version 
and `xmax` has the identity (transaction ID) of the deleting transaction, 
or zero for an undeleted row version [1]. With these virtual columns, 
PostgreSQL tracks changes that occurred during insert, updates, and 
deletes inside the transaction block for commit as well as for rollback and 
to provide a consistent view of data for select statements used for long- 
running reports. The WAL files are used for rollback and recovery, which 
roll backs aborted transactions and replays the committed transactions. 
The main advantage of MVCC concurrency control is that its readers 
don’t block writers and vice versa where user action is not required and is 
managed by PostgreSQL Server.

The default isolation level is **READ COMMITTED**.
#### Example
tabela
```
 id | produkt |    date    
----+---------+------------
  1 |         | 
```

Sesja NR 1. | Sesja NR 2.
```
postgres=# start transaction ;
START TRANSACTION
postgres=*# select *,xmin,xmax from test where id=1; 
 id | produkt | date | xmin | xmax 
----+---------+------+------+------
  1 |         |      |  860 |    0
(1 row)

postgres=*# update test set produkt='czajnik' where id=1;
UPDATE 1
postgres=*# select *,xmin,xmax from test where id=1; 
 id | produkt | date | xmin | xmax 
----+---------+------+------+------
  1 | czajnik |      |  864 |    0
(1 row)
```

Sesja NR 2.

W tym samym czasie:
```
postgres=# start transaction ;
START TRANSACTION
postgres=*# select *,xmin,xmax from test where id=1;
 id | produkt | date | xmin | xmax 
----+---------+------+------+------
  1 |         |      |  860 |    0
(1 row)
-- po update w sesji 1
postgres=*# select *,xmin,xmax from test where id=1;
 id | produkt | date | xmin | xmax 
----+---------+------+------+------
  1 |         |      |  860 |  864
(1 row)
```
Sesja NR 2 ciagle widzi wartość ID=1. PostgreSQL, żeby rozpoznać jakie dane powinien pokazać używa kolumn xmin i xmax. Popatrzmy na nie, w transakcji NR 1 mamy xmin 860 oraz xmax 0, w NR 2 xmin 860 i xmax 864. Dzięku temu PG wie, żę ktoś dokonały zmian ale ich nie pokazuje.

Sesja NR 1
```
postgres=*# commit;
COMMIT
```
Sesja Nr 2
```
postgres=*# select *,xmin,xmax from test where id=1;
 id | produkt | date | xmin | xmax 
----+---------+------+------+------
  1 | czajnik |      |  864 |    0
(1 row)
```


#### Isolation level

For the `alter system` command, the scope is for the entire database, 
and with the `set transaction` command, the scope is for individual sessions. 
Here are examples:
```
postgres=# ALTER SYSTEM SET default_transaction_isolation TO 'REPEATABLE READ';
postgres=# ALTER SYSTEM SET default_transaction_isolation TO 'SERIALIZABLE';
```

To set isolation level for the session or for individual transactions, you 
must use the command inside a translation block of begin and end. Here is 
an example:
```
BEGIN;
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
– Run transations
END;
```
If you do not set inside the block, you will receive this error:
```
postgres=# SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
WARNING: SET TRANSACTION can only be used in transaction blocks
```
The default transaction level is displayed with the show command:
```
postgres=# SHOW default_transaction_isolation;
default_transaction_isolation
-------------------------------
read committed
```

With Postgres catalog views, `pg_locks`, `pg_blocking_pids()`,  
`pg_blocked_pid()`, `pgrowlocks`, and `pg_stat_activity`, you can identify 
the row level, table level, page level, and block level lock.
You have to determine the age of the long-running transactions and 
advise the application team to disconnect or terminate long-running 
queries to avoid “oldest x min is far in the past.” You can determine the 
long- running query by subtracting the current time with xact_start in the 
view pg_stat_activity. 

#### Long-Running Status Check
```
SELECT substr(query,1,40),pid,backend_start,xact_start,now()-
xact_start seconds from pg_stat_activity where xact_start is 
not null;
```