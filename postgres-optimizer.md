---
tags:
  - database
  - performance
  - postgres
  - sql
  - tuning
---

# Postgres optimizer

* https://github.com/ghdrako/doc_snipets/wiki/Postgresql-performance-parameters-tunning
* https://github.com/ghdrako/doc_snipets/wiki/postgres-parallel


* https://github.com/postgres/postgres/blob/master/src/backend/optimizer/README
* https://www.postgresql.org/docs/current/runtime-config-query.html#RUNTIME-CONFIG-QUERY
* https://github.com/ghdrako/doc_snipets/wiki/postgres-extension-pg_hint_plan

Statystyki jakie wykorzystuje optimizator
* https://www.postgresql.org/docs/current/planner-stats.html

Sprawdź czy różnica między `estimated rows` a `actual rows` w `EXPLAIN ANALYZE` jest duża. Jeśli tak – planista ma błędne dane.
```
ANALYZE nazwa_tabeli;
```

#### Planner Method Configuration
PostgreSQL oferuje cały zestaw przełączników (tzw. Planner Method Configuration), które pozwalają „nakierować” optymalizator na konkretną ścieżkę. Można je podzielić na trzy główne kategorie: 
* metody dostępu, 
  * `enable_seqscan` - skanowanie sekwencyjne (cała tabela po kolei). Jeśli to wyłączysz, Postgres będzie za wszelką cenę próbował użyć indeksu.
  * `enable_indexscan`
  * `enable_indexonlyscan`
  * `enable_bitmapscan` - Skanowanie bitmapowe. Łączy zalety skanowania indeksowego i sekwencyjnego (czyta indeks, buduje bitmapę stron i czyta je w optymalnej kolejności).
* algorytmy złączeń 
  * `enable_nestedloop`
  * `enable_hashjoin`
  * `enable_mergejoin` 
* parametry kosztowe.
  * `seq_page_cost` - Koszt odczytu strony sekwencyjnie z dysku.	1.0
  * `random_page_cost` - Koszt odczytu strony w sposób losowy (indeks).	4.0 Na nowoczesnych dyskach SSD różnica między odczytem sekwencyjnym a losowym jest minimalna. Często zaleca się ustawienie tego parametru na 1.1 lub nawet 1.0, co zachęca Postgresa do częstszego korzystania z indeksów.
  * `cpu_tuple_cost` - Koszt procesora na przetworzenie jednego wiersza.	0.01
  * `effective_cache_size` - Informacja dla planisty, ile pamięci RAM (systemowej) jest dostępnej na cache danych.	4GB
* Inne ważne parametry sterujące
  * `geqo` (Genetic Query Optimizer): Jeśli łączysz bardzo dużo tabel (domyślnie 12 lub więcej), Postgres przestaje sprawdzać wszystkie kombinacje i przechodzi w tryb algorytmu genetycznego. Możesz to wyłączyć lub podnieść próg geqo_threshold.
  * `jit` (Just-In-Time compilation): W wersji 12+ Postgres potrafi kompilować zapytania "w locie". Przy bardzo skomplikowanych zapytaniach analitycznych pomaga, ale przy krótkich (OLTP) narzut na kompilację może spowolnić zapytanie. Możesz go wyłączyć przez SET jit = off.
  * `max_parallel_workers_per_gather`: Decyduje o tym, czy zapytanie zostanie wykonane równolegle (na wielu rdzeniach CPU). Ustawienie na 0 wyłącza równoległość.
#### Disable nested loop
* https://www.postgresql.org/docs/current/runtime-config-query.html#GUC-ENABLE-NESTLOOP
```
-- dla sesji
SET enable_nestedloop = off;
```
```
-- dla zapytania
BEGIN;
SET LOCAL enable_nestedloop = off;
-- Twoje zapytanie
SELECT * FROM tabela1 JOIN tabela2 ON ...;
COMMIT;
```
Trwale:
```
-- dla bazy
ALTER DATABASE moja_baza SET enable_nestedloop = off;
-- dla usera
ALTER ROLE moj_uzytkownik SET enable_nestedloop = off;
```
#### Row estimation
* https://postgres.fm/episodes/row-estimates

### default_statistics_target 
* https://postgresqlco.nf/doc/en/param/default_statistics_target/

Parametr kontroluje ilość danych statystycznych zbieranych przez system o tabelach i indeksach podczas analizy (czyli procesu gromadzenia danych statystycznych na potrzeby optymalizacji zapytań). Określa domyślną liczbę histogramów i próbki wartości, które PostgreSQL gromadzi dla każdej kolumny podczas wykonywania komendy `ANALYZE`. Wyższa wartość parametru może prowadzić do bardziej precyzyjnych planów zapytań, ale zwiększa czas analizy. Domyslna wartosc to 100 ale można ją ustawić w zakresie od 0 do 10 000. Dla kolumn o niejednolitym rozkladzie wartosc ta nalezy zwiekszyc.
```
# SHOW default_statistics_target;
100
# SELECT stavalues1
             FROM [pg_statistic](https://pgpedia.info/p/pg_statistic.html)
            WHERE starelid = 'foo'::regclass\gx {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101}
# SET default_statistics_target TO 10;
# ANALYZE foo;
# SELECT stavalues1
             FROM [pg_statistic](https://pgpedia.info/p/pg_statistic.html)
            WHERE starelid = 'foo'::regclass\gx
{1,11,21,31,41,51,61,71,81,91,101}

```
default jest 100 powino byc co najmniej 1000

Parametr można ustawić globalnie, dla konkretnej tabeli lub dla konkretnej kolumny:
* Globalnie (postgresql.conf)
```
default_statistics_target = 200
```
Po zmianie restart lub wymuszenie ponownego wczytania konfiguracji `SELECT pg_reload_conf()`
* Dla tabeli
```
SELECT format(
          'ALTER TABLE %s ALTER %I SET STATISTICS 1000',
          attrelid::regclass,
          attname
       )
FROM pg_attribute
WHERE attrelid = 'pgbench_tellers'::regclass
  AND attnum > 0 \gexec
```
* Dla kolumny
```
ALTER TABLE nazwa_tabeli ALTER COLUMN nazwa_kolumny SET STATISTICS 200;
```
* Dla sesji
```
SET default_statistics_target TO 10;
```
The amount of information stored in `pg_statistic` by `ANALYZE`, in particular the maximum number of entries in the `most_common_vals` and `histogram_bounds arrays` for each column, can be set on a column-by-column basis using the ALTER TABLE SET STATISTICS command, or globally by setting the [default_statistics_target](https://www.postgresql.org/docs/current/runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET) configuration variable. Raising the limit might allow more accurate planner estimates to be made, particularly for columns with irregular data distributions, at the price of consuming more space in `pg_statistic` and slightly more time to compute the estimates. Conversely, a lower limit might be sufficient for columns with simple data distributions.

#### Monitor progres operation
* https://pgpedia.info/p/pg_stat_progress_create_index.html
```
select * from pg_stat_progress_create_index
```

### Query procesing
* Parsing
* Rewriting
* Optimize the logical plan and convert it into an execution plan.
* Execute (interpret) the plan and return results.

#### Optimalize
The DBA can only interact with the database in the optimization phase, trying to help PostgreSQL better understand the statement and optimize it correctly whenever PostgreSQL is not doing an optimal job 

If the statement involves ***more than 12 table joins**, the optimizer does not iterate all the possibilities but rather executes a genetic algorithm to find a compromise way to access the data. The compromise is between the time spent in computing the path to the data and finding a not-too-bad access path.

The optimizer divides the set of actions to pass to the executor in **nodes**; a node is an action to execute in order to provide the final or an intermediate result.

#### Nodes that the optimizer uses
* Sequential nodes
  * Sequential Scan (Seq Scan) 
  * Index Scan, Index-Only Scan, and Bitmap Index Scan 
  * Nested Loop, Hash Join, and Merge Join 
  * The Gather and Merge parallel nodes
* Index nodes
  * Index Scan - reads the chosen index, and from that, it goes seeking the tuples, reading again from the storage.
  * Index-Only Scan - use when can extract all the required information directly from the index.
  * Bitmap Index Scan - builds a memory bitmap of where tuples that satisfy the statement clauses are, and then this bitmap is used to locate those tuples. Bitmap Index Scan is usually associated with Bitmap Heap Scan
* Join nodes
  * Nested Loop: both tables are scanned in a sequential or in-dexed-based method and every tuple is checked to see whether there is a match.Nested Loop is not forced to perform a sequential scan on both tables, and, in fact, depending on the context, every table could be walked in a sequential or indexed-based access method.
  *  Hash Join node: the inner table is mapped into a hash, which is a set of buckets containing the tuples of the table; the outer table is then walked and for every tuple extracted from the outer table, the hash is searched to see whether there is a match.
  * Merge Join involves a step of sorting: both the tables are fi rst sorted by the join key(s), and then they are walked sequentially. For every tuple of the outer table, all the tuples that do match in the inner
* Parallel nodes - setup time to distribute the job among parallel processes, as well as the time and resources needed to return the results of every single process.
  * Gather nodes - A parallel execution plan always involves two types of Gather nodes: a plain Gather node and a Gather Merge node.
  * Parallel scans - Parallel Seq scan, or index scans like Parallel Index and Parallel Index-Only scans and, Parallel Bitmap Heap scans
  * Parallel joins - tries to keep the inner table accessed in a non-parallel way (assuming such a table is small enough) and performs parallel access to the outer table.Parallel Hash Join in the case of Hash Join, the inner table is computed as a hash by every parallel process, which therefore requires every parallel process working on the outer table to compute the same results for the inner table.
  * Parallel aggregations When the fi nal result set is made by the aggregation of different parallel subqueries, there must be a parallel aggregation, which is the aggregation of every single parallel part.
This aggregation happens in different steps: fi rst, there is a Partial Aggregate node, done by every parallel process that produces a partial result set. After that, a Gather node (or Gather Merge) collects all the partial results and passes the whole set to the Finalize Aggregate node, which sequentially assembles the fi nal result.

You can force PostgreSQL to perform a parallel plan, even if the preceding values are not satisf i ed, with an extra conf i guration parameter – ``debug_parallel_query`` – which is set to ``off`` by default:
```
SHOW min_parallel_table_scan_size;
SHOW min_parallel_index_scan_size;
SHOW debug_parallel_query ;
```
* Utility nodes - used in a plan to achieve the fi nal result.
  * Sort node - statement involves an ordering of the result that is a clause such as ORDER BY
  * Limit node - query has an output limitation, such as a LIMIT clause
  * Append node - UNION ALL
  * Distinct node - Union, Distinct
  * GroupAggregate node - Group BY
  * WindowAgg node - managing the tuple aggregation required by the window function. 
  * CTEScan node responsible for the join between the CTE subquery and the real table.
  * Materialize node - If a CTE join requires the materi-alization of a dataset



#### Node cost
Every node is associated with a cost, which is the estimation of how expensive, in terms of com-putational resources, the execution of the node will be. Of course, every node has a variable cost that depends on the type and quantity of the input, as well as the node type.
PostgreSQL provides a list of costs, expressed in arbitrary units, for the main type of operations that a node can perform. Computing the cost of a node is, therefore, the computation of the cost of the single operations that the node performs multiplied by the number of times these operations are repeated, and this depends on the size of the data that the node has to evaluate.

```
SELECT name, setting  
  FROM pg_settings  
  WHERE name LIKE 'cpu%\_cost'  OR name LIKE '%page\_cost'  
  ORDER BY setting DESC;
```

Costs can change depending on the computation power of your system; in particular, having enterprise-level SSD storage disks can decrease your random_page_cost to 1.5, which is almost the same as a sequential page cost.

Recomendation for ssd
```
random_page_cost = 1.1 
```

Recomendation for spin disk
```
random_page_cost = 2
```




Data Access Algorithms:
* **Full scan**
There are two separate physical operations used by PostgreSQL to retrieve rows via indexes:
* **index scan** 
* **bitmap heap scan**
 In an index scan, the database engine reads each entry of the index that satisfies the filter condition and retrieves blocks in index order.
Because the underlying table is a heap, multiple index entries might point to the same block. To avoid multiple reads of the same block, the bitmap heap scan implemented in PostgreSQL builds a bitmap indicating the blocks that contain needed rows. Then all rows in these blocks are filtered. An advantage of the PostgreSQL implementation is that it makes it easy to use multiple indexes on the same table within the same query, by applying logical ANDs and ORs on the block bitmaps generated by each index.
* index-only scan

For relatively slow rotating drives, index-based access is preferable only if selectivity does not exceed 2–5%. For SSDs or virtual environments, this value can be higher.


#### join_collapse_limit
![obraz](https://github.com/user-attachments/assets/bcec3f43-fa45-456d-89f0-b6b8974817d2)


```
set join_collapse_limit=1;  -- wymuszenie kolejnosci łaczenia tabel zgonie z zapytaniem
explain(timing,analyze) SELECT *
FROM x1 JOIN x2 on (x1.id=x2.id)
        JOIN x3 on (x2.id=x3.id)
        JOIN x4 on (x3.id=x4.id)
        JOIN x5 on (x4.id=x5.id)

```
Defaultowo jest 8 czyli ze postgres rozwaza kolejnosc polaczenia tylko dla pierwszych 8 tabel a pozostalle laczy wedlug kolejnosci. Jest to kompromis miedzy czasem planowania a czasem wyonania bo ilosc ombinacji ktore trzeba rzowazyc rosnie wykladniczo. 