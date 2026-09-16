---
tags:
  - database
  - performance
  - postgres
  - sql
  - tuning
---

# Postgresql performance parameters tunning

* https://www.postgresql.org/docs/current/runtime-config.html

Key areas of Postgres tunning include:
* **Configuration Parameter Tuning**: This involves modifying variables such as memory allocation, disk I/O settings, and concurrent connections based on specific hardware and requirements.
* **Query Optimization**: This includes analyzing query execution plans, identifying slow queries, and optimizing them through appropriate indexing techniques, query rewriting, or utilizing advanced features such as partial indexes or materialized views.
* **Hardware Optimization**: Ensuring that the CPU, memory, and storage components meet the performance requirements of the database workload is essential.
* **Statistics and Monitoring**: By enabling and analyzing performance statistics and using monitoring tools such as Grafana, Datadog, and Foglight Monitoring and Management, you can identify bottlenecks and track query performance over time.
* **Index Tuning**: PostgreSQL offers various types of indexes, including B-tree, hash, and generalized inverted indexes (GIN/GiST). Selecting the appropriate index type, creating composite indexes, and regularly analyzing and reindexing the database can significantly improve query speed.
* **Schema Design**: Evaluating the database schema design and making adjustments such as partitioning large tables, eliminating redundant data, and denormalizing tables for frequently accessed information can enhance performance.
* **Connection Pooling**: Minimizing connection overhead and improving response times for frequently accessed data can be achieved bymimplementing connection pooling and caching strategies.
* **Load Balancing and Replication**: Scaling the database system horizontally by distributing the workload across multiple servers using techniques such as connection pooling, read replicas, or a primary replica replication setup.
* **Memory Management**: Since PostgreSQL’s performance heavily relies on efficient memory usage, monitoring and adjusting key memory-related configuration parameters such as `shared_buffers` , `work_mem` , and `effective_cache_size` can have a significant impact on performance.


#### Setting parameters:
* Cluster level - `postgresql.conf` or `ALTER SYSTEM SET param=val`
* Database level - `ALTER DATABASE db1 SET param=val`
* User/Role level - `ALTER ROLE bob SET param=val`  `ALTER ROLE bob IN DATABASE SET param=val`
* Session level `SET param=val`

#### Context
`SELECT DISTINCT context FROM pg_settings;`
* internal - set at compile time, can't be change (e.g. block_size,server_version, wal_segment_size)
* postmaster - requires restart of server e.g. archive_mode, max_connections
* sighup - requires reload of config file e.g. archive_command, max_wal_szie `pg_ctl reload` or `SELECT pg_reload_conf();`
* superuser-backend - requires reload of config file , doesn't change in a session after it has started can be set by superuser
* backend - requires reload of config file , doesn't change in a session after it has started
* superuser - can be set by superuser for the server or session will affect existing sessions
* user - can be set by user,  any user can set in their own session e.g. search_patch,work_mem,random_page_cost

#### Show parameter
* `SHOW param`
* pg_settings view

![obraz](https://github.com/user-attachments/assets/bdfc1bfe-67b6-462c-a5c1-97022613293f)
![obraz](https://github.com/user-attachments/assets/2c074c53-3da8-4b33-be34-28e29ea195d2)

#### Most important parameters
* Connections/Sessions
   * listen_addresses

![obraz](https://github.com/user-attachments/assets/1811e93d-2ffd-4128-bb2d-5be19ce2650c)

   * max_connections

![obraz](https://github.com/user-attachments/assets/e0a8375b-7e2b-4039-a5d5-b56b8e19993f)
```
max_connections = max(4 * number of CPU cores, 100)
```

   * idle_in_transaction_session_timeout  

![obraz](https://github.com/user-attachments/assets/c12360a3-d532-410c-a52e-88604bddecd5)

* Memory
   * shared_buffers

![obraz](https://github.com/user-attachments/assets/f0cc7d53-9443-4e27-a2ce-e1d935da6c93)

* https://github.com/ghdrako/doc_snipets/wiki/postgres-buffer-cache

OLTP usage may benefit from having a large shared memory that can fit the part of the dataset that’s in use, whereas the same large shared_buffers may be wasted on an OLAP workload that only visits each buffer once. The default unit used for shared_buffers is the buffer (8192 bytes), so you’re specifying how many buffers to allocate. The default size of the shared buffer is 128 MB.The parameter can only be altered or set at the server start.

* systemy oltp 25-40% ram-u maszyny ( RAM >= 1GB)
* systemy olap 15-25% ram-u maszyny - dominuja full scany i lepiej pamiec dac do `work_mem`

Im większy shared_buffers, tym większy powinien być `max_wal_size`, żeby checkpointy nie były za częste - minimalizacja disk IO.


   * work_mem - usawiac na poziomie sesii które tego potrzebują a nie globalnie
![obraz](https://github.com/user-attachments/assets/d3f49fe2-fc20-48f3-8937-ab31ff1fa09a)
The memory is only allocated as it's used rather than in a big up-front allocation.So effectively the `work_mem` value is the maximum, while the minimum is always zero.

```
SHOW work_mem;
```
set in session
```
SET work_mem TO '16MB'; 
```
set globally
```
in postgresql.conf:
work_mem = 16MB

# Then reload the config using a query:
select pg_reload_conf();

# Or run the reload from the command line:
pg_ctl reload -D postgres\data
```

It refers to the memory available to a single operation – one individual hash, bitmap scan or sort – and so even a single query can use several times the defined value. 

If this value is specified without units, it is taken as **kilobytes**.. Possible units available are “kB”, “MB”, “GB” and “TB” The default value is four megabytes (4MB). This is generally acknowledged to be too small for most modern systems. For example, [ Christophe Pettus](https://youtu.be/XUkTUMZRBE8?t=304) suggests that 16MB is a good starting point for most people.

Hash-based operations are generally more sensitive to memory availability than equivalent sort-based operations. The memory limit for a hash table is computed by multiplying `work_mem` by `hash_mem_multiplier`(>=PostgreSQL 13). This makes it possible for hash-based operations to use an amount of memory that exceeds the usual work_mem base amount. 

Sort-based(Order by, distinct, and merge joins)operations are generally less sensitive to memory availability than the hash-based operations. 



   * maintenance_work_mem

![obraz](https://github.com/user-attachments/assets/246722fa-d964-4ae2-8350-19b02c03b7ed)
The amount of memory allocated to perform maintenance activities on the database, like creating indexes, altering tables, vacuuming, data loading, etc. Usually, when these operations are being performed, there’s an increase in disk I/O operations, as the changes have to be written to disk. 
The optimal way for this would be to perform as many operations as possible in memory and write the final output to disk, thereby reducing the expensive disk I/O operations. So having at least 1 GB of memory for maintenance work is a good starting point.

Vacuum, create index and add foreign keys are maintenance operations, and `maintenance_work_mem` is the amount of memory for these operations. 

The default setting is 64 MB.Because a database session can only process one of these operations at a time, its value can be set larger than work_mem . Vacuuming performance and restoration of database dumps can be improved by having higher settings set. It is advisable to say do not set the value too
high because the `autovacuum_max_workers` times this memory may be assigned when an autovacuum runs.

* Temp_buffers
The space used for temporary tables is called `temp_buffers` . Each database session requires a certain amount of memory for temporary buffers. The default setting of this value is 8 MB.For this setting to be changed, it must be done before the first use of the temporary tables within the session and can only be changed within individual sessions. There will be no effect, if there are any subsequent changes of this value during the session. Temporary buffers are allocated in the session as needed up to the limit given by `temp_buffers`.


* Logging
   * log_min_duration_statement

![obraz](https://github.com/user-attachments/assets/032d4333-bfdd-4a7b-b58c-e7a3b0c574c4)

   * log_line_prefix

![obraz](https://github.com/user-attachments/assets/c07be06f-5740-4d82-a375-f935e480fe05)

* WAL
   * wal_buffers

![obraz](https://github.com/user-attachments/assets/d9edd6f1-34f0-49a3-819c-c959ad794ee6)

 This cannot be less than 64 KB or more than the size of one WAL segment, which is typically 16 MB.

   * checkpoint_timeout

![obraz](https://github.com/user-attachments/assets/d4f555b5-b423-44f4-bff4-bed91a525135)
sets the interval between checkpoints

  * checkpoint_completion_target 
defines the fraction of time
between checkpoints dedicated to completing a checkpoint. 
   
   * max_wal_size

![obraz](https://github.com/user-attachments/assets/50045809-2896-4b07-895e-2bb34aa24bac)

   * synchronous_commit
This parameter determines whether commits wait for WAL to be written to disk before returning a success status to the client. Disabling synchronous_commit can improve performance at the cost of reliability, as data might be lost if a crash occurs before the WAL is flushed.

* Query Tunning

   * effective_cache_size -> make sure effective_cache_size + shared_buffers + 5%(for os) <=100% RAM

![obraz](https://github.com/user-attachments/assets/c9fe4134-000c-40ff-9fb7-f02345e769ff)

System operacyjny też cache’uje dane (np. kiedy pliki są czytane z dysku). Gdyby optymalizator patrzył tylko na `shared_buffers`, to widziałby np. 4 GB cache, podczas gdy system realnie ma np. 64 GB RAM i trzyma w nim masę danych tabeli. Wtedy optymalizator zaniżyłby realne szanse na cache hit, przez co wybrałby np. pełny scan zamiast index scana. Czyli `effective_cache_size` = prognoza „ile danych realnie zmieści się w RAM, licząc razem z OS cache”. Wyznaczanie jako effective_cache_size ≈ shared_buffers (Postgres) + średnia ilość pamięci używanej przez systemowy page cache. Najczęściej ustawia się go na 50–75% całej pamięci RAM serwera. W linuksie mozna sprawdzic ile jest na page cache za pomoca `cat /proc/meminfo | grep -E "MemTotal|Cached|Buffers"`.
Tam „Cached” to pamięć trzymana przez system na dane z plików.


   * random_page_cost

![obraz](https://github.com/user-attachments/assets/9ed9ac06-5fd9-431a-9bd1-24a7a8835107)

* don't touch !
   * fsync

![obraz](https://github.com/user-attachments/assets/af579fb3-7e83-4321-ba93-072758b6abf5)

   * autovacuum

![obraz](https://github.com/user-attachments/assets/ead2ed6a-69f0-45ae-831b-d9bac15cc63d)
 



#### General step
   1. Tune your operating system for Postgres (which is effectively tuning your OS for just about any database.
   2. Tune your Postgres server parameters for your hardware and OS.
   3. Ensure there is not excessive table bloat involved with the queries you are concerned about.
   4. Evaluate if you have any query operations that spilling over to the disk
   5.  Check to ensure your table statistics are up to date.
   6.  We will evaluate how to tune your queries if steps 1-5 didn’t fix your performance issues.



Tunning
* https://wiki.postgresql.org/wiki/Tuning_Your_PostgreSQL_Server
* https://pgtune.leopard.in.ua
* https://pgconfigurator.cybertec.at/
* https://severalnines.com/blog/pgtune-alternatives-clustercontrol-postgresql-configuration/
Tuning tools
* [dbForge Studio for PostgreSQL](https://www.devart.com/dbforge/postgresql/studio/query-profiler.html) helps to identify productivity bottlenecks, and provides PostgreSQL performance tuning.
* [postgresqltuner.pl](https://github.com/jfcoz/postgresqltuner) script can analyze the configuration and make tuning recommendations.
* [PgBadger](https://pgbadger.darold.net/) analyse PostgreSQL logs to generate performance reports.
* [pgMustard](https://www.pgmustard.com/) provides tuning advice based on EXPLAIN ANALYZE output.
* [pgTuning](https://pgtune.leopard.in.ua/) help you tune the PostgreSQL configuration.
* [ClusterControl](https://severalnines.com/product/clustercontrol) alternative to pgTuning
* [explain.depesz](http://explain.depesz.com/) PostgreSQL's explain analyze made readable

Memory management
* https://www.postgresql.org/docs/current/runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-MEMORY
* https://www.enterprisedb.com/postgres-tutorials/how-tune-postgresql-memory
* https://severalnines.com/blog/what-check-if-postgresql-memory-utilization-high/
* https://dba.stackexchange.com/questions/185880/analyze-memory-usage-of-postgresql-why-is-it-growing-constantly/285423#285423
* https://dba.stackexchange.com/questions/18484/tuning-postgresql-for-large-amounts-of-ram
According to section [E.2.3.1.4. General Performance](https://postgresql.org/docs/13/release-13.html%20PostgreSQL) PostgreSQL has following behavior until version 13: "Previously, hash aggregation was avoided if it was expected to use more than work_mem memory. [...] once hash aggregation had been chosen, the hash table would be kept in memory no matter how large it got — which could be very large if the planner had misestimated". Using high work_mem value results in hash aggregation getting chosen more often and you end up going over any set memory limits as a result. With PostgreSQL version 13.0 or greater the memory usage will not go above work_mem setting and PostgreSQL will use temporary files on disk to handle the resource requirements instead if planner estimate is really bad. With version 12.x or lesser the actual memory usage is unlimited if hash aggregation is chosen due planner misestimation.



#### Updates
PostgreSQL never performs updates in place. Instead, a new version of an item (e.g., a table row) is inserted and stored in a free space in the same or a newly allocated block, while the previous version is not overwritten immediately. A VACUUM operation removes them and consolidates the free space in a block when old versions are no longer needed forcurrently running transactions.

in general, new versions are inserted into different locations, and therefore all indexes on the table must be modified. To reduce this negative effect, PostgreSQL uses a technique that sometimes is referred to as HOT(heap-only tuples); an attempt is made to insert the new version into the same block.If the block has sufficient free space and the update does not involve modifying any indexed columns, then there is no need to modify any indexes.

PostgreSQL utilizes first commit wins stategy.

Referential integrity constraints in PostgreSQL are implemented using system triggers, so all observations regarding integrity constraints are applicable for triggers.




### Parameters
* https://www.crunchydata.com/blog/optimize-postgresql-server-performance
* https://pgconfigurator.cybertec.at/
* https://pgtune.leopard.in.ua/#/   # calculate tunning settings for postgres
* https://sites.google.com/site/itmyshare/database-tips-and-examples/postgres/useful-sqls-to-check-contents-of-postgresql-shared_buffer
* http://www.fibrevillage.com/database/134-useful-sqls-to-check-contents-of-postgresql-shared-buffer
* https://www.postgresql.org/docs/current/runtime-config-resource.html
```
SHOW ALL ;
select * from pg_settings;
TABLE pg_settings ;
select * from pg_file_settings ;
TABLE pg_file_settings ;

select pg_size_bytes(setting) * 8192/1024/1024
   from pg_settings
   where name = 'shared_buffers';

select current_setting('block_size');

select p.*,case unit from pg_settings p where p.name in ('shared_buffers','wal_buffers','effective_cache_size','work_mem','maintenance_work_mem');

```
### Local Memory Area

In PostgreSQL, each backend process allocates local memory for query processing; each area is divided into sub-areas whose sizes are either fixed or variable.

The sub-areas are as follow.
#### work_mem
work_mem speed up grouping and sorting. 
```
SHOW work_mem ;
SET work_mem TO default; -- 4MB
SET work_mem TO '1 GB';
```


**work_mem can be applied to every subquery, so a query with 5 HASHJOINS might cost 5*work_mem**. And for worst-case scenarios, you should also think of multiple sessions consuming this amount (again a **reason to keep max_connections low**).

The executor uses this area for sorting tuples by `ORDER BY` and DISTINCT operations. It also uses it for joining tables by merge-join and hash-join operations.

This parameter specifies the amount of memory allocated for each worker process used for sorting and hashing. Increasing this value can improve query performance by allowing more data to be sorted or hashed in memory.

The value of [work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-WORK-MEM) is used for complex sort operations, and defines the maximum amount of memory to be used for intermediate results, such as hash tables, and for sorting.

Important to ensure that the  work_mem  value is not set too high - because the system will try to allocate  ``work_mem``  several times over for each concurrent sort operation.

Because of this important caveat, it's ideal to **set the global value for  work_mem at a relatively low value, and then alter any specific queries themselves to use a higher  work_mem  value**:
```
SET LOCAL work_mem = '256MB';
SELECT * FROM db ORDER BY LOWER(name);
```

#### maintenance_work_mem
This parameter is used for some kinds of maintenance operations (VACUUM, REINDEX).

While  work_mem  specifies how much memory is used for complex sort operations, [maintenance_work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM)  specifies how much memory is used for routine maintenance tasks, such as VACUUM, CREATE INDEX, and similar.

Unlike  work_mem, however, only one of these maintenance operations can be executed at a time by a database session. As a result, most systems do not have many of these processes running concurrently, so it's typically safe to set this value much larger than work_mem, as the larger amounts of available memory could improve the performance of vacuuming and database dump restores.

The default value for  maintenance_work_mem  is 64MB.

#### max_parallel_maintenance_workers
* https://www.cybertec-postgresql.com/en/postgresql-parallel-create-index-for-better-performance
PostgreSQL 11+ is able to build btree indexes in parallel. max_parallel_maintenance_workers controls the maximum number of worker processes that can be used by CREATE INDEX. As for every parallel operation, PostgreSQL will determine the number of workers based on table sizes. When indexing large tables, index creation can see drastic improvements.

#### Temp_buffers
The executor uses this area for storing temporary tables. This is local to each session, you should multiply this with the number of active sessions to get the maximum amount it can reach.

### Shared Memory Area


#### Shared buffer pool

This parameter specifies the amount of memory allocated for shared memory buffers used for caching data. Increasing this value can improve read performance by reducing the frequency of disk reads.

PostgreSQL uses 'double buffering', meaning that PostgreSQL uses its own internal buffer as well as kernel buffered IO. In short, this means that data is stored in memory twice.

Generally speaking, the value for ``shared_buffers`` should be **roughly 25% of the total system RAM for a dedicated DB server**. The value for ``shared_buffers`` should never be set to reserve all of the system RAM for PostgreSQL. A value over 25% of the system RAM can be useful if, for example, it is set such that the entire database working set of data can fit in cache, as this would greatly reduce the amount of time reading from disk.

#### wal_buffers
WAL buffer is a buffering area of the WAL data before writing it to a persistent storage.

Write-Ahead Logging (WAL) is a standard method for ensuring integrity of data. Much like in the shared_buffers setting, PostgreSQL writes WAL records into buffers and then these buffers are flushed to disk.

The default size of the buffer is set by the  [wal_buffers](https://www.postgresql.org/docs/current/runtime-config-wal.html#GUC-WAL-BUFFERS) setting- initially at 16MB. If the system being tuned has a large number of concurrent connections, then a higher value for  wal_buffers can provide better performance.

#### effective_cache_size

The effective_cache_size value provides a 'rough estimate' of the number of how much memory is available for disk caching by the operating system and within the database itself, after taking into account what's used by the OS itself and other applications.

This value is used only by the PostgreSQL query planner to figure out whether plans it's considering would be expected to fit in RAM or not. As such, it's a bit of a fuzzy number to define for general use cases.

A conservative value for  effective_cache_size  would be 1/2 of the total memory available on the system. Most commonly, the value is set to 75% of the total system memory on a dedicated DB server, but can vary depending on the specific discrete needs on a particular server workload.

If the value for effective_cache_size  is too low, then the query planner may decide not to use some indexes, even if they would help greatly increase query speed.

#### Commit Log
The, commit log (CLOG) keeps the states of all transactions, and is part of the concurrency control mechanism. The commit log is allocated to the shared memory and used throughout transaction processing.

PostgreSQL defines the following four transaction states.
* IN_PROGRESS
* COMMITTED
* ABORTED
* SUB-COMMITTED


#### max_connections
This parameter specifies the maximum number of concurrent connections allowed to the server. Increasing this value can improve scalability by allowing more clients to connect to the server simultaneously.

### Disk - tunning parameter
``random_page_cost` is the cost for a seek+read on the disk. It is relative to the`` sequential_disk_cos``t, which is 1. The default (4) for ``random_page_cost`` is set too high for modern machines and network storage, normally it can be lowered to between 2 and 1.x. For SSD disks yould even set it to 1.0, since seeking is almost for free on SSDs.



### Query plan

explain (analyze) select * from users where customer_id < 'ID_HERE'::uuid

When you run ANALYZE what that's doing behind the scenes is computing stats about the distribution of data in your tables. One of those stats is called histogram_bounds, which is range of equally spaced buckets that ANALYZE built after randomly sampling the table. 

what's in that histogram via the [pg_stats table](https://www.postgresql.org/docs/9.3/view-pg-stats.html)

SELECT array_length(histogram_bounds, 1) histogram_size,
       tablename, 
	   attname, 
	   histogram_bounds
FROM pg_stats WHERE tablename = 'users';

analyze users;


### Unlogged table
An **UNLOGGED** table can be created with less I/O because it does not write WAL. It is better than a temporary table because it doesn't disappear if you disconnect and then reconnect. If you are choosing to use an unlogged table, then you are telling PostgreSQL that you are able to recreate the contents of that table in the (unlikely) event of a crash. Because you lose its contents after a crash.
```
CREATE UNLOGGED TABLE dup_cust AS

SELECT *
FROM ...
```
### Lock table
to prevent any INSERT, UPDATE, or DELETE operations
```
LOCK TABLE new_cust IN SHARE ROW EXCLUSIVE MODE;
```

### Row identity
In Postgres  we use hidden column named ``ctid``. It denotes the physical location of the row you are observing – for example, duplicate rows will all have different ctid values. 

We can use to remove duplicates:
```
BEGIN;
LOCK TABLE new_cust IN SHARE ROW EXCLUSIVE MODE;

CREATE TEMPORARY TABLE dups_cust AS
SELECT customerid, min(ctid) AS min_ctid
FROM new_cust
GROUP BY customerid
HAVING count(*) > 1;

DELETE FROM new_cust
USING dups_cust
WHERE new_cust.customerid = dups_cust.customerid
AND new_cust.ctid != dups_cust.min_ctid;

COMMIT;

VACUUM new_cust;
```

The ``BEGIN`` and ``COMMIT`` commands wrap the ``LOCK`` and ``DELETE`` commands into a single transaction, which is required. Otherwise, the lock will be released immediately after being taken.

Another reason to use a single transaction is that we can always roll back if anything goes wrong

#### JIT
JIT pozwala silnikowi bazy danych na kompilowanie fragmentów zapytania SQL bezpośrednio do kodu maszynowego (procesora) w trakcie jego wykonywania.

Zamiast standardowego "interpretowania" planu zapytania krok po kroku, PostgreSQL używa biblioteki LLVM, aby stworzyć zoptymalizowany program dedykowany dla tego jednego, konkretnego zadania.

Głównym celem JIT jest przyspieszenie zapytań obciążających procesor (CPU-bound). Skupia się na trzech obszarach:
* Ewaluacja wyrażeń: Przyspiesza obliczenia w klauzulach WHERE, SELECT (np. operacje matematyczne, logiczne), które muszą być wykonane dla każdego wiersza.
* Deformowanie krotek (Tuple deforming): Przyspiesza proces wyciągania konkretnych kolumn z surowego rekordu zapisanego na dysku do pamięci.
* Inlining (Rozwijanie funkcji): Bezpośrednio wstawia kod małych funkcji (np. wbudowanych operatorów) w miejsce ich wywołania, eliminując narzut związany z "przeskakiwaniem" do innej części kodu.

JIT błyszczy w scenariuszach typu OLAP (Analityka) oraz w hurtowniach danych.
* Długo trwające zapytania: Jeśli zapytanie analizuje miliony wierszy i trwa kilka sekund lub minut.
* Złożone obliczenia: Gdy masz dużo zagnieżdżonych funkcji matematycznych lub logicznych.
* Agregacje i sortowanie: Operacje GROUP BY, SUM, AVG na ogromnych zbiorach danych zyskują najwięcej.
* Wysoka powtarzalność operacji na wierszach: Im więcej wierszy przetwarza zapytanie, tym bardziej koszt "skompilowania" kodu zwraca się w czasie jego błyskawicznego wykonania.

Natomiast nie nadaje sie sie do systemow OLTP:
* Krótkie zapytania (milisekundy): Kompilacja JIT zajmuje czas (często od 10 do 50 ms). Jeśli Twoje zapytanie normalnie trwa 5 ms, a z włączonym JIT system spędzi dodatkowe 30 ms na kompilacji, to spowolniłeś bazę kilkukrotnie!
* Wysokie obciążenie CPU: Proces kompilacji (LLVM) jest bardzo intensywny dla procesora. W systemach o dużym natężeniu ruchu (tysiące zapytań na sekundę) JIT może doprowadzić do 100% użycia CPU.
* Błędy w starszych wersjach: W początkowych wersjach (PostgreSQL 11/12) JIT potrafił powodować wycieki pamięci w specyficznych sytuacjach.

Parametr | Opis
-- | --
jit = on/off | Główny przełącznik.
jit_above_cost | Próg kosztu, powyżej którego PG spróbuje użyć JIT (domyślnie 100,000).
jit_optimize_above_cost | Próg dla drogich optymalizacji LLVM (domyślnie 500,000).
jit_inline_above_cost | Próg dla wstawiania funkcji "in-line" (domyślnie 500,000).

W EXPLAIN ANALYZE jeśli JIT został użyty, zobaczysz na samym dole raportu sekcję:
```
JIT:
  Functions: 3
  Options: Inlining true, Optimization true, Expressions true, Deforming true
  Timing: Generation 1.259 ms, Inlining 12.310 ms, Optimization 25.110 ms, Emission 18.210 ms, Total 56.889 ms
```
Total" – to czas dodany do wykonania zapytania na samą kompilację

Rekomendacja
* Dla aplikacji webowych (OLTP): Zostaw jit = on, ale upewnij się, że progi jit_above_cost są ustawione wysoko, aby JIT nie aktywował się dla prostych SELECT po kluczu głównym.
* Dla raportowania/BI: Upewnij się, że JIT jest włączony i masz zainstalowane biblioteki LLVM na serwerze.


when JIT compilation is enabled, PostgreSQL will check your query, and if it happens to be time-consuming enough, highly optimized code for your query will be created on the fly (just-in-time).

* Configuring JIT

To use JIT, it has to be added at compile time (when running ./configure). The following configuration options are available:
```
 --with-llvm build with LLVM based JIT support
...
 LLVM_CONFIG path to llvm-config command
```
Some Linux distributions ship an extra package containing support for JIT. If you want to make use of JIT, make sure those packages are installed.
Once you have made sure that JIT is available, the following configuration parameters will be available so that you can fine-tune JIT compilation for your queries:
```
#jit = on                         # allow JIT compilation
#jit_provider = 'llvmjit'         # JIT implementation to use
#jit_above_cost = 100000          # perform JIT compilation if
                                  # available
                                  # and query more expensive,
                                  # -1 disables
#jit_optimize_above_cost = 500000 # optimize JITed functions
                                  # if query is
                                  # more expensive, -1 disables
#jit_inline_above_cost = 500000   # attempt to inline operators and
                                  # functions if query is
                                  # more expensive,
                                  # -1 disables
```
`jit_above_cost` means that JIT is only considered if the expected cost is at least 100,000 units.

* running queries
```
SET jit TO off;
SET jit TO on;
```


```
ALTER ROLE user1 SET jit TO off; 
ALTER ROLE user1 RESET jit; 
```