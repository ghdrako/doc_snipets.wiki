---
tags:
  - database
  - performance
  - postgres
  - sql
  - tuning
---

# Postgres explain performance query plan auto explain optimalization

* https://github.com/ghdrako/doc_snipets/wiki/postgres-execution-plan

* https://momjian.us/main/writings/pgsql/optimizer.pdf
* https://momjian.us/main/writings/pgsql/beyond.pdf

Strategia optymalizacji zapytan
1. Wlaczyc logowanie wolnych zapytan
```
ALTER SYSTEM SET log_min_duration_statement = 1000; — 1 sekunda
SELECT pg_reload_conf ();
```
Przeglądanie wolnych zapytań z logu: bash `grep 'duration' /var/log/postgresql/postgresql.log`
2. Uzyskać plan wykonania
```
EXPLAIN (ANALYZE, BUFFERS, TIMING) SELECT …;
```
Pokazuje rzeczywisty czas, pracę z pamięcią podręczną i czasy działania
3. Znajdź wąskie gardło 
  * Który węzeł jest najdroższy? 
  * Czy na dużej tabeli jest Seq Scan? 
  * Jaki typ połączenia jest używany? 
  * Czy statystyki są aktualne? Czy jest rozjazd miedzy przewidywaniem optymalizatora a rzeczywista iloscia rekordow w nodzie ?
4. Optymalizacja
  * Dodanie indeksu - pomaga uniknac seq scan przy WHERE, ORDER BY ...
  * Przepisanie zapytania np zamias warunku z or lepiej dwa zapytania polaczone `UNION ALL`
  * `SET work_mem ='64MB';`
  * `ANALYZE flowers;`





#### Description
* https://www.pgmustard.com/docs/explain
* https://pganalyze.com/docs/explain/setup/google_cloud_sql/01_auto_explain_check
* https://www.postgresql.org/docs/current/using-explain.html

#### Visualizers
* A query plan visualizer is built-in to the PgAdmin
* https://www.depesz.com/tag/unexplainable/
* https://explain.depesz.com/
* https://www.pgmustard.com
* https://flame-explain.com/visualize/input
* [explain.dalibo.com](https://explain.dalibo.com/)
* https://deepwiki.com/dalibo/explain.dalibo.com/1-overview
* https://github.com/chriserin/pg_explain/ - cli visualizer


* https://pganalyze.com/docs/explain



#### work_mem
* EXPLAIN (ANALYZE, BUFFERS) 
* Sort Method: external merge  Disk: 13896kB 
* external merge disk means that work_mem is too small
* `SET work_mem = '28MB'; `



#### Fast Row Count Estimates
```
EXPLAIN SELECT * FROM movies WHERE rating = 'NC-17' AND price < 4.99;
```



The first row in the plan is always a node, and the other node rows are indented to the right and have an arrow
as a prefix **(->)**. The other lines in the plan provide information about the node they are **under**;
therefore, in the preceding example, the Sort Key row is additional information to the Sort node.

Another approach to distinguish node rows from additional information is to consider that **every
node line has the cost, rows, and width attributes in parentheses**.

Once you have discovered the nodes of the query, you have to find out the very first node, which
is usually the most indented one, and also the one with the **lowest startup cost**;
```
EXPLAIN ( FORMAT JSON ) SELECT * FROM categories;
```
outputs in  `TEXT`, `XML`, `JSON`, and `YAML`

`JSON` format provides not only a different structure to the query plan but also a different and **more rich set of information**. 

#### EXPLAIN ANALYZE
The `ANALYZE` mode of `EXPLAIN` enhances the command by effectively running the query to explain. It prints out the best plan to execute the query and it runs the query, also reporting back some statistical information.

While ``EXPLAIN`` can only estimate the costs of a node, the ``EXPLAIN ANALYZE`` provides feedback on the execution time (expressed in milliseconds), the effective number of rows, and how many times a node has been executed (loops).

```
EXPLAIN ANALYZE SELECT * FROM posts;
```

Adding more options require paranthesis:
```
EXPLAIN (ANALYZE, BUFFERS) 
SELECT * FROM film 
WHERE release_date > '2023-10-01'::date;
```

Using the ANALYZE or VERBOSE options without any others does not require parenthesis. However, adding more options to EXPLAIN ANALYZE requires that all 
options be contained in parentheses. 


``EXPLAIN ANALYZE`` can also be invoked by passing ANALYZE as an option to EXPLAIN, as follows:
```
EXPLAIN ( ANALYZE ) SELECT * FROM categories ORDER BY title DESC;
```
The option form of `EXPLAIN ANALYZE` is handy when you want to add other options to EXPLAIN,


#### Explain options
* `VERBOSE` option
```
EXPLAIN (VERBOSE on) SELECT * FROM categories;
```
* `SETTING` option
```
SET work_mem TO '32MB';
EXPLAIN (SETTINGS on) SELECT * FROM posts ORDER BY created_on DESC;
```
* `BUFFERS` option
Add the BUFFERS argument to EXPLAIN to get insight into the amount of data
being  fetched  (the  IO).  The  amount  of  data  being  fetched  adds  latency  to
retrieval speed. Selecting less data will likely result in faster queries.

Using to check whether Postgres reads data from shared memory buffers or retrieves it from disk.
```
EXPLAIN (ANALYZE, BUFFERS on) SELECT * FROM posts;
```
```
 QUERY PLAN
----------------------------------------------------------------------------
 Index Scan using player_stats_pkey on player_stats  (cost=0.29..8.30 rows=1
                                             (actual time=0.042..0.044 rows=
   Index Cond: (player_id = 250)
   Buffers: shared hit=3
 Planning Time: 0.119 ms
 Execution Time: 0.076 ms
 (5 rows)
```
The `Buffers: shared hit = 3` metric implies that Postgres read all the data  from memory without needing to access the disk. Specifically, it read three
 pages while scanning the index and retrieving the requested data from the table.



* `WAL` option
```
EXPLAIN (ANALYZE on, WAL on, FORMAT yaml) INSERT INTO... 
```

```
EXPLAIN (analyze, verbose, costs, timing, buffers)
```
* analyze true will actually execute the query
* verbose true will add some more information to the plan (such as column information). costs true will show information about costs. 
* timing true is equally important, as it will provide us with good runtime data so that we can see where in the plan time gets lost. 
*  buffers true, which can be very enlightening.


#### auto_explain
* https://www.postgresql.org/docs/current/auto-explain.html

auto_explain can log plans when a statement exceeds a certain duration.

auto_explain does add some overhead.

Only on dev en we can set auto_explain.log_min_duration to 0, so that all queries are logged.

auto-explain triggers when a running query is slower than a specified threshold, and then dumps the execution plan of the query in the PostgreSQL logs. 

The auto-explain module is configured via a set of ``auto_explain`` parameter options that can be inserted in the PostgreSQL configuration (the ``postgresql.conf`` file), but you need to remember that in order to activate the module, you need to restart the cluster.

All the settings for auto-explain are named in the namespace `auto_explain`, therefore any parameter has a prefix that starts with auto_explain.; the main settings are the following ones:
* ``auto_explain.log_min_duration`` (default -1) is the threshold of time a statement must take before it is logged. Any statement requiring more time than this setting will appear in the cluster logs with its EXPLAIN output.

Queries that take longer to execute than this value are candidates to be logged, after 
considering additional settings. Setting this to a zero or a low value (100ms or less), is not 
recommended, otherwise there will be significant overhead simply trying log nearly 
every query. 
* ``auto_explain.log_format`` and ``auto_explain.log_level`` control the format of the out-put, in terms of text, JSON, YAML, XML and the level at which such output will be logged (e.g., INFO).
* ``auto_explain.log_verbose``, if turned on, provides more verbose information in the out-put.
* ``auto_explain.sample_rate``  (default: 1) is a value between 0 and 1 indicating the sampling rate of a session. For example, 0.5 means that one statement out of two will be logged.
Once a query has exceeded the execution time threshold, sample some fraction of the 
queries that could be logged. This is a fractional value between 0 and 1. By default, 
auto_explain will sample all queries that exceed the minimum time. Setting this value 
correctly can take some time and is very dependent on your application, the load on 
your database server, and how often you expect queries to exceed the timing threshold.

Generally, the lower your logging threshold, the smaller fraction of plans you 
should sample. The higher the execution time threshold is set, the more queries you 
should log. 
The only drawback to a lower sampling frequency is that you can miss logging 
some execution plans if a query is long but runs infrequently. Even though it is eligible, 
it might not be sampled and there’s no way to go back and retrieve the query plan 
later. We recommend doing some back of the napkin calculations based on your 
typical transactions per second and start with some fraction of that number. If you 
continue to miss logged execution plans for queries of interest, consider raising the 
minimum execution time parameter along with the sampling rate so that more query 
plans are logged, but only for queries that are truly slow and of interest. 

* ``auto_explain.log_nested_statements`` is a boolean value that determines whether “in-ner” statements have to be logged on their own. For example, if this option is turned on when logging a function call, statements that also happen inside the function will be logged and explained.
* ``auto_explain.log_analyze``  (default: off) is a boolean value that indicates whether the logged state-ment must also report EXPLAIN ANALYZE values, mainly the actual timing. Be aware that taking per-node timing information can be resource-demanding and thus can slow down the whole query. When this parameter is turned on, other settings can be turned on to provide the same information that EXPLAIN ANALYZE does:
* ``auto_explain.log_buffers``, when turned on, provides information about the buffer’s utilization.
* ``auto_explain.log_wal``, when turned on, provides information about the WAL produced by a query.
* ``auto_explain.log_timing``, when turned on, provides per-node timing information.
* ``auto_explain.log_triggers``, when turned on, provides information about trigger exe-cutions within a statement.
* ``auto_explain.log_settings``, when turned on, reports settings different from the clus-ter-wide conf i guration.

This setting determines if auto_explain logs an estimated query plan or executes 
EXPLAIN ANALYZE to acquire actual runtime metrics. Estimated plans are cheaper to 
create and have significantly lower impact on the execution and logging process, 
however, there is less actionable data to help identify the nodes of the plan which need 
attention. 
You will get the most valuable information by turning this on, however, you will 
incur more overhead on each query. 


In order to install and configure the module, let’s start simple and add the following two settings to the cluster configuration in `postgresql.conf`:
```
session_preload_libraries = 'auto_explain' 
auto_explain.log_min_duration = '100ms' 
```
The first line tells PostgreSQL to load the library related to the auto-explain module, while the second instruments the module to trigger whenever a query takes longer than 100 milliseconds to conclude. Of course, you can raise the query duration or lower it, depending on your needs.


```
test=# LOAD 'auto_explain';
test=# SET auto_explain.log_analyze TO on;
test=# SET auto_explain.log_min_duration TO 500;
```

```
session_preload_libraries = 'auto_explain';
```


#### EXPLAIN Output
When you execute a query with EXPLAIN ANALYZE, PostgreSQL generates an execution plan that consists of several components:
* **Plan Tree**: The execution plan is represented as a tree structure. Each node in the tree corresponds to an operation (e.g., scan, join, filter) performed during query execution.
* **Cost Estimates**: PostgreSQL estimates the cost of each operation based on factors like I/O, CPU, and memory usage.
* **Actual Execution Times**: The actual time spent executing each operation during query execution.
* **Statistics**: Information about the number of rows processed, memory usage, and other relevant metrics.




![obraz](https://github.com/user-attachments/assets/3a328706-eba1-4664-9eee-3c536e35263b)



Common Output Columns
* **Node Type**: Describes the type of operation (e.g., Seq Scan, Index Scan, Hash Join).
* **Relation Name**: The name of the table or index being accessed.
* **Startup Cost**: The estimated cost before starting the operation.
* **Total Cost**: The total estimated cost for the entire query.
* **Actual Rows**: The actual number of rows processed.
* **Actual Time**: The actual time spent executing the operation.

Node start with an arrow (->) except first one node (highest) called root

##### Node types
Type of scans
1. Sequencial scan
2. Index scan
3. Bitmap heap scan


* Sequential Scan (Seq Scan) - full table scan
![obraz](https://github.com/user-attachments/assets/aa0ac6a2-e568-4ba8-a0fb-b75002ae49e4)

* Index Scan (Index Only Scan) - Indicates an index lookup
![obraz](https://github.com/user-attachments/assets/4d8236bc-b1c6-4ef1-b733-0bb3c3505d1b)

![obraz](https://github.com/user-attachments/assets/18d2fad2-4009-4dcd-b678-5b31f0669763)
![obraz](https://github.com/user-attachments/assets/b6cb3373-cbc8-4760-97ef-9a0bfce5d11e)


**Bitmap Index Scan** first, means it will scan the index first and form a bitmap of which pages need to be pulled data from that will happen in the upper level (Bitmap Heap Scan).**Bitmap Heap Scan** it means instead of looking for the entire disk, it will only look through the bitmap disk. The result is mapped in memory based on the result of the Bitmap Index Scan. 

![obraz](https://github.com/user-attachments/assets/efa73249-c2c3-4e77-88a9-c4fb068e1994)


The **Bitmap Index Scan** happens when the result set will have a high selectivity rate with respect to the search conditions (i.e., there is a high percentage of rows that satisfy the search criteria). In this case, the planner will plan to scan the entire index, forming a bitmap of which pages on disk to pull the data out from (which happens during the Bitmap Heap Scan step). This is better than a Sequential Scan because it only scans the relevant pages on disk, skipping the pages that it knows relevant data does not exist. Depending on the statistics available to the optimizer, it may not be advantageous to do an Index Scan or an Index-Only Scan, but it is still better than a Sequential Scan.

**Index-Only Scan** is a scan of the index that will pull the relevant data without having to visit the actual table. This is because the relevant data is already in the index.


Type of joins
* nested loop
  * with iner sequence scan
  * with inner index scan
* [hash join](https://stormatics.tech/blogs/understanding-hash-aggregates-and-hash-joins-in-postgresql)
* merge join


![obraz](https://github.com/user-attachments/assets/4ea1e4a7-5689-4071-93c8-e9e92af4a3d5)
![obraz](https://github.com/user-attachments/assets/13c78d18-368e-488c-8926-aec475e0d6cd)
index in inner table must exist
![obraz](https://github.com/user-attachments/assets/711ff154-b0b2-498f-9ac2-30887c273dda)
![obraz](https://github.com/user-attachments/assets/a58bbb0a-4c0f-4567-ba1f-f31dab999fd1)



W planie zapytania PostgreSQL (EXPLAIN ANALYZE) zawsze widzisz dwa czasy w nawiasach, np.:
```
(actual time=129.197..139.841 rows=10 loops=1)
```
To oznacza:
* 129.197 → czas rozpoczęcia zwracania pierwszego wiersza (ang. `startup time`)
* 139.841 → czas zakończenia zwracania ostatniego wiersza (ang. `total time`)

Przy Sort:

PostgreSQL musi najpierw wczytać i posortować cały zestaw wejściowy → dlatego pierwszy wiersz pojawia się dopiero po skończeniu sortowania.

Gdy już ma posortowane dane w pamięci (lub na dysku, jeśli nie zmieściły się w RAM), wtedy ich zwracanie to tylko szybkie odczytywanie z bufora → więc od pierwszego do ostatniego wiersza czas jest minimalny.

Index Scan:

Index Scan → mały startup, większy odstęp do total (wyniki lecą strumieniem).

Sort → duży startup, mały odstęp do total (wyniki lecą dopiero po całym przygotowaniu

W planie zapytania PostgreSQL (EXPLAIN ANALYZE) zawsze widzisz dwie perspektywy cost i actual, np.: 
```
(cost=0.00..20918.10 rows=423910 width=4)(actual time=0.085..52.527 rows=333333 loops=3)
```
1. rows=423910 (sekcja cost/plan)
To jest szacunek planisty (Postgres estymuje liczbę wierszy na podstawie statystyk, histogramów, rozkładu wartości w kolumnach itp.).To nie są faktyczne dane. To prognoza, która pomaga optymalizatorowi wybrać plan.
2. rows=333333 (sekcja actual) To jest rzeczywista liczba wierszy, które operator zwrócił w trakcie wykonywania zapytania. W tym przypadku faktyczne dane różnią się od szacunku. To oznacza, że statystyki tabeli lub selektywność warunków były niedokładne.
3. loops=3 Ta liczba mówi, że operator był wykonany 3 razy (np. w pętli Nested Loop). Czyli faktyczna całkowita liczba zwróconych wierszy = 333333 * 3 = 999999. Warto zwrócić uwagę: liczba wierszy w rows=... w linii actual dotyczy jednego przebiegu operatora.

W EXPLAIN parametr `width=4` oznacza średni rozmiar jednego wiersza zwracanego przez ten operator, w bajtach. width nie mówi o tym, ile faktycznie zajmują wiersze w pamięci/dysku podczas wykonania zapytania, tylko jak Postgres to szacuje w fazie planowania.