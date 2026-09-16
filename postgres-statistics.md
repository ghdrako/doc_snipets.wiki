---
tags:
  - database
  - postgres
---

# Postgres statistics

* https://www.youtube.com/watch?v=ApAClPFJ_rU
* https://github.com/ghdrako/doc_snipets/wiki/postgres-statistics-table

#### Surowe statystyki 
* `pg_statistic` – przechowuje dane z ANALYZE (rozkłady wartości kolumn, selektywności). To jest statystyka do planera zapytań, nie do monitoringu.
* `pg_statistic_ext` – rozszerzone statystyki (korelacje, wielokolumnowe).

#### Reset stats when needed (not casually in prod):
```
SELECT pg_stat_reset();
SELECT pg_stat_reset_shared('bgwriter');
SELECT pg_stat_reset_single_table_counters('public', 'mytable');
```

### Normal statistics

Dokladnosc statystyki - ANALYZE co jakiś czas pobiera losową próbkę wierszy i na jej podstawie tworzy m.in. histogramy (częstotliwość występowania danych).
Parametr `default_statistics_target` kontroluje, jak duża jest ta próba. Domyślna wartość to zazwyczaj 100. Oznacza to, że PostgreSQL zbierze informacje o 100 najczęstszych wartościach i utworzy histogram o 100 przedziałach.

* globalnie - powieksza sie dla duzych baz aby optymalizator dokładniej rozumiała rozkład ogromnej ilości danych
```
SET default_statistics_target = 1000;
```
* dla pojedynczej kolumny ktora sprawia problemy bo np ma nierownomierny rozkad danych
```
ALTER TABLE ... ALTER COLUMN ... SET STATISTICS N;
```
* można sztucznie wymusić liczbę unikalnych wartości w kolumnie
```
ALTER TABLE nazwa_tabeli ALTER COLUMN nazwa_kolumny SET (n_distinct = 10000);
```
Dokładność histogramu i MCV dla tej kolumny podczas zbierania statystyk

* dla rozszerzonych statystyk
```
ALTER STATISTICS my_stats SET STATISTICS 1000;
```
 


#### User friendly statistics views - PG_STAT* Views

Rodzina widoków i funkcji zaczynających się od pg_stat_*. Na przyklad:
* `pg_stat_activity` → bieżące sesje i zapytania,
* `pg_stat_all_tables` / `pg_stat_user_tables` / `pg_stat_sys_tables` → statystyki tabel,
* `pg_stat_all_indexes` / `pg_stat_user_indexes` / `pg_stat_sys_indexes` → statystyki indeksów,
* `pg_stat_database` → statystyki na poziomie baz danych,
* `pg_stat_database_conflicts` - konflikty replikacji na poziomie baz danych.
* `pg_stat_io` (od PG 15) → statystyki I/O,

Postgres interna statistics
* activity statistic
* data statistic (rozklad danych)

W postgres 9.4 jest okolo 104 metryk.

![obraz](https://github.com/user-attachments/assets/fefd92a3-6f9f-47ad-a125-f3c71026aa6e)
![obraz](https://github.com/user-attachments/assets/5d208646-440f-46f5-ba52-ad587aaf9e11)

#### pg_stat_database
![obraz](https://github.com/user-attachments/assets/dda45e63-9d8f-4f18-b2c6-c4bf45a87c57)

* cache hit ratio 
 90 % to ok

![obraz](https://github.com/user-attachments/assets/67ea1138-7a15-4ced-9d39-e70b87d349a5)

* anomalie

![obraz](https://github.com/user-attachments/assets/93951cdf-03d6-4a65-b3d3-a351f6bbf3b8)
#### pg_stat_bgwriter
![obraz](https://github.com/user-attachments/assets/3892cb9a-ed3f-4ee9-8be8-259d0ac098ba)

* checkpoints

![obraz](https://github.com/user-attachments/assets/89c3d9ae-dba5-49a5-bb1b-bf81c172a717)

* Background writer

![obraz](https://github.com/user-attachments/assets/515af7fe-de4a-4c55-aa2e-675e97bffbd2)

#### pg_stat_replication
![obraz](https://github.com/user-attachments/assets/716424aa-ef18-492b-b6d3-32054e172ada)

* czy replikacja nadaza ze zmianami
 
![obraz](https://github.com/user-attachments/assets/46df1e8d-dd70-4c0a-bad6-dac41cb6e68e)

* przyczyny nienadazania repliki ze zmianami

![obraz](https://github.com/user-attachments/assets/549fec79-18b0-4ccf-96f1-54664aa1e36e)

#### pg_stat_all_tables
![obraz](https://github.com/user-attachments/assets/57faddea-101b-4777-a8b9-378f7b7bf55e)

* sequencial scan - mozna stroic dodajac indeksy

![obraz](https://github.com/user-attachments/assets/6e2841c5-1901-4ebc-bb6c-a107f4c2bd16)

* rozmiar tablicy

![obraz](https://github.com/user-attachments/assets/7e59c1d4-726c-464a-862d-caad0f502517)

* write activity

![obraz](https://github.com/user-attachments/assets/129f74e8-2e55-4c50-a8d2-423417b52763)

* hot update - update ktory nie powoduje zmiany indeksu. Gdy update - czyli insert trafia do tej samej strony to index ktory wskazywal nie musi sie mieniac(delete i insert) bo wskazuje na wlasciwa strone

![obraz](https://github.com/user-attachments/assets/cce32321-53aa-493f-b885-b103d779584d)

* fillfactore - jaki procent strony moga zapelnic inserty - reszta jest zarezerwowana na updaty - aby sie wykonywaly jakio hot update

![obraz](https://github.com/user-attachments/assets/114e1019-9347-4f78-94b8-f3400d3d5079)

* autovacuum queue 

![obraz](https://github.com/user-attachments/assets/a45968a4-18c7-463c-bcdb-f8de297f771a)
 
* https://github.com/avito-tech/dba-utils/blob/master/munin/vacuum_queue

#### pg_stat_all_indexes
![obraz](https://github.com/user-attachments/assets/1771b91a-66c0-4686-a73b-3b5daff50a8e)


* using indexes 

![obraz](https://github.com/user-attachments/assets/fbc9cd54-fed6-4f68-8290-475725fdbd43)


   * https://www.databasesoup.com/2014/05/new-finding-unused-indexes-query.html
   * https://github.com/dataegret/pg-utils/blob/master/sql/low_used_indexes.sql

#### pg_stat_activity
![obraz](https://github.com/user-attachments/assets/0ad25aa6-b1e0-43bb-9c6d-c2ff08983ee1)

* aktywnosc w bazie
![obraz](https://github.com/user-attachments/assets/1f3bf029-400e-4256-b3cd-deb043224e66)

* długie tranzakcje
![obraz](https://github.com/user-attachments/assets/c36fa843-b54c-4e11-ba46-51b835ce4d8d)

* idle transaction
![obraz](https://github.com/user-attachments/assets/185a97b3-4744-47bf-bf42-5d79d5907d67)

* blokady
![obraz](https://github.com/user-attachments/assets/b5d4eda8-4689-4813-9806-f8e57a179c19)
 

### Data Statistic 
```
select schemaname,relname,seq_scan,idx_scan,last_analyze,last_autoanalyze,autoanalyze_count,n_live_tup,n_mod_since_analyze,last_analyze
from pg_stat_user_tables
where n_live_tup>0
order by last_analyze nulls first,n_live_tup desc
```

User friendly views because PG_STAT tables are optimised to store on disk and hard to read.
![obraz](https://github.com/user-attachments/assets/9a6b6b38-a383-42b5-ace3-e333d3ec6ed4)
![obraz](https://github.com/user-attachments/assets/cafabf8d-ce7e-4601-ab5f-de59e6bb59f8)
![obraz](https://github.com/user-attachments/assets/8f2cc620-fabc-4c17-851f-b9082eb010f6)
![obraz](https://github.com/user-attachments/assets/bd4fb9d2-d0a2-44bf-ae14-e3d4ee400970)

#### Statistic gathered by default:
![obraz](https://github.com/user-attachments/assets/a85bdde9-4b2e-48f0-95cd-b78f95a5980f)
![obraz](https://github.com/user-attachments/assets/a1a468ff-0c21-4df6-bb1a-52fc2dd558f3)

#### Use statistic by Query Planer
![obraz](https://github.com/user-attachments/assets/df168904-84e3-45ea-83ad-ed41f2764856)



The **statistic collector** collects various statistics about tables, indexes, and database activity, providing valuable insights into data distribution and access patterns. This information is then used by the statistic analyzer, which analyzes the collected statistics and updates them accordingly. By enabling these components and regularly analyzing the statistics, database administrators can ensure that the query planner makes accurate decisions based on the actual data distribution, resulting in more efficient query execution and improved overall performance of the PostgreSQL database.

* Enabling the statistic collect or postgresql.conf
```
track_counts = on
```
* Querying statistics
```
SELECT * FROM pg_stat_all_tables WHERE relname = 'testings';
```
* [default_statistics_target](https://www.postgresql.org/docs/current/runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET)

* Analyzing statistics
```
ANALYZE <Table_Name>;
VACUUM ANALYZE <Table_Name>; -- command to perform both vacuuming and analysis simultaneously.
```

```
ALTER TABLE users
ALTER COLUMN first_name SET STATISTICS 5_000;
ANALYZE users;
SELECT
attname,
n_distinct,
most_common_vals
FROM pg_stats
WHERE schemaname = 'rideshare'
AND tablename = 'users'
AND attname = 'first_name';
-- -[ RECORD 1 ]----+---------------------------------------------------
-- attname | first_name
-- n_distinct | -0.9931146
-- most_common_vals | {Alonso,Fred,Harris,Corey,
-- Dominique,Jamal,Marion,Mary,Reed,Sam,Sandy,Stevie}
-- Set statistics target back to default of 1000
```

#### pg_stats system view
* https://www.postgresql.org/docs/current/view-pg-stats.html


#### Extended statistics
* https://www.postgresql.org/docs/current/sql-createstatistics.html
* https://www.citusdata.com/blog/2018/03/06/postgres-planner-and-its-usage-of-statistics/
* https://www.cybertec-postgresql.com/en/postgresql-create-statistics-advanced-query-optimization/

`pg_statistic_ext` (informacje o typie statystyki) oraz `pg_statistic_ext_data` (konkretne dane)


```
alter statistics my_stats set statistics 1000;
```
oznacza cel próbkowania (target) używany przy ANALYZE, ale dotyczy statystyki wielokolumnowej (np. dependencies, mcv, ndistinct). Dokładność estymacji zależności/MCV/ndistinct. my_stats to nazwa statystyki ktora podalismy przy CREATE STATISTICS



You can define additional statistics that will be collected when you next analyze the table:
```
CREATE STATISTICS cust_stat1 ON state, area_code FROM cust;
```
The execution time of `ANALYZE` will increase to collect the additional stats information, plus there is a small increase in query planning time, so use this sparingly when you can confirm this will make a difference. If there is no benefit, use `DROP STATISTICS` to remove them again. By default, 
multiple types of statistics will be collected—you can fine-tune this by specifying just a few types of statistics if you know what you are doing.
Unfortunately, the statistics command doesn’t automatically generate names, so include the table name in the statistics you create since the name is unique within the database and cannot be repeated on different tables.

Additionally, you cannot collect statistics on individual fields within JSON documents at the moment, nor collect dependency information between them; this command only applies to whole column values at this time.


The goal of `CREATE STATISTICS` is to mitigate problem with correlation with columns which cause wrong estimation and wrong plan.
You can manually force postgres to link two columns. There are three types of statistics you can create:
* Functional dependencies
* Multivariant N-distinct Count
* Multivariant MVC list

##### Dependencies
Describe a dependency between two columns:
* Related columns in exp Counry and City
* The values of two columns vary together (column a= column b+1)
```
CREATE STATISTICS my_stat (dependencies) on country,city FROM facilities;  -- tworzy struktury danych w widoku systemowym pg_statistic_ext,pg_statistic_ext_data ale puste
ANALYZE facilities;  -- wylicza faktyczne statystyki dla tabeli
```
##### Multivariant N-distinct Count
For each column you have a ndistinct.

During a GROUP BY , calculating the number of distinct groups can be wrong when the columns are linked.
To improve estimation number of group  you can do:
```
CREATE STATISTICS (ndistinct) on category,title FROM baseline_measurements;
-- lub definjujac nazwe statystyki
CREATE STATISTICS my_stat (ndistinct) on category,title FROM baseline_measurements;
``` 
#####  Multivariant MCV(Most Common Values) list
This is the same idea than MCVs, but for more then one column. It will aggregate the frequency of combined columns.

statystyki najczęściej występujących kombinacji wartości.Przydatne, gdy niektóre pary/trójki wartości występują bardzo często.

The difference with functional dependencies is that MCV list support other operators like <,>,<=,>= then two others (only support =). So its prefered using this statistic. 
```
CREATE STATISTICS my_stat (mcv) on organ_system, adverse_event_term FROM reported_events;
```
##### Extended statistics Limitation
Because histogran isn't supported in extended statistics, they are only accurate:
* For MCV
* If the restof your dataset is evenly distributed

#### Configuration to improve statistics
* `default_statistics_target`: default is 100, can go from 1 to 10000 - how many values is in MCV in whole db (every columns) 
* ` ALTER TABLE reported_events ALTER COLUMN organ_system SET STATISTICS 1000;` - only on specified column
*  `ALTER TABLE foo SET (n_distinct=value);`
    * Positive value = exact nb of distinct
    * Negative value = percentage of the overall rows; -1 = each value is unique; -0.5 each value appears twice
* Filtering columns: `ANALYZE foo(bar);`

#### Gather statistics
While analyzing a table, postgres will gather statistic on the table in this steps:
1. Gather the sample rows
2. Compute statistics on those sample rows according to the data type
3. Inserting/updating into pg_statistics tables


The number of rows is based on the number on how many values we want to compute (`default_statistic_target` parameter). Number of rows by default: 300*100

Postgres will go through the table and uses a reserviour sampling algorithm(Vitter)
1. Initialize list of sample rows
2. Scan rows until the list is full
3. Each new row has (to extremaly simplify) a probability of 1/num of rows to be selected
4. If row is selected, replace a random row in the existing list

