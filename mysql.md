---
tags:
  - database
  - mysql
---

# Mysql

* https://proxysql.com/


* https://github.com/github/gh-ost

* https://scalegrid.io/blog/mysql-point-in-time-recovery/

* https://mysqlexplain.com/

MySQL, often pronounced  was co-founded by Michael “Monty” Widenius, David Axmark, and Allan Larsson (co-founder of MySQL AB, essential in shaping the business behind MySQL).

Mysql is database server with a pluggable storage engine architecture.
A storage engine is the component responsible for:
* How data is physically stored on disk
* How indexes are structured
* How transactions are handled
* How locking and concurrency work
This means that in MySQL, the behavior of a table is not defined only by SQL; it is also defined by the storage engine behind it. Two tables in the same database can behave differently, even if they have identical schemas.

### Some of the most notable include the following.
#### Core/general-purpose engines:
* InnoDB: Default engine, transactional, ACID-compliant
* MyISAM: Legacy engine, non-transactional, fast reads
* MEMORY (HEAP): Stores data in RAM for fast access
#### Specialized Storage Engines
* ARCHIVE: Optimized for storing large volumes of historical data with minimal storage
* CSV: Stores data in plain text CSV files
* FEDERATED: Allows tables to reference data from remote MySQL servers
#### Clustered/distributed engines:
* NDB (MySQL Cluster): Designed for distributed, high-availability systems 
#### Advanced/less common engines:
* MERGE (MRG_MYISAM): Combines multiple MyISAM tables into one
* BLACKHOLE: Accepts data but does not store it (used for replication/testing)
* EXAMPLE: A sample engine used for demonstration purposes


### InnoDB
The default engine in modern MySQL systems.  It supports full ACID-compliant transactions, 
meaning changes to data are handled safely and can be committed or rolled back as 
a unit. It uses row-level locking, which allows multiple users to modify different rows 
in the same table simultaneously without blocking each other unnecessarily. InnoDB 
also enforces foreign key constraints, ensuring that relationships between tables 
remain valid.
InnoDB includes built-in crash recovery mechanisms through the use 
of redo logs, which help restore the database to a consistent state after a failure. It also 
implements multi-version concurrency control (MVCC), allowing readers to access 
consistent snapshots of data even while updates are happening. Altogether, InnoDB 
behaves like a modern, fully transactional database engine designed for real-world 
applications where data integrity and concurrency are critical.

###  MyISAM
 It does not support transactions, which means changes are immediately applied and cannot be 
rolled back. It relies on table-level locking, so when one operation modifies a table, other 
operations may have to wait, even if they are accessing different rows. MyISAM also 
does not support foreign keys, so relationships between tables are not enforced at the 
database level.
While it was historically faster for simple read operations, this performance came at 
a cost. Without transactional safety or crash recovery mechanisms, MyISAM tables are 
more vulnerable to corruption, especially in the event of system failures or unexpected 
shutdowns. What it gains in speed, it sacrifices in reliability and data integrity.

#### Database
 A “database” in MySQL is roughly comparable to a “schema” in PostgreSQL, while a PostgreSQL “database” is a higher-level container that sits inside a cluster. You cannot freely query across databases the way you might switch between MySQL databases.  In MySQL, you typically connect to the server and then choose a database to work with. In PostgreSQL, you connect to a specific database within a cluster from the start, and switching contexts is not as fluid.



Default Page size 16KB (in postgres 8kb)

Trade-off
* Dropping a table takes a global lock that prevents the execution of ANY QUERY until the underlying files for the table are removed from the filesystem. Under many circumstances
* There's no way to enforce that clients will only use SQL strict mode. You have to trust your clients. According to the manual, if client A does stuff with strict mode on and client B does stuff with strict mode off, data corruption will occur.

Multimaster
* Galera cluster for that.reply
* Group Replicationreply
* And percona xtradb cluster 