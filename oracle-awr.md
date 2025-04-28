### AWR (Automatic Workload Repository) 

AWR zbiera dane o obciążeniu systemu i zapytaniach SQL co określony interwał (domyślnie 1 godzina) i przechowuje je w historycznych migawkach (snapshots). Możemy te dane wykorzystać do:
* Identyfikacji wolnych zapytań.
* Analizy zużycia zasobów (CPU, I/O, pamięć).
* Optymalizacji indeksów i statystyk.
* Wykrywania problemów wydajnościowych w bazie danych.

#### Tworzenie raportu AWR
Aby wygenerować raport AWR, możemy użyć SQL*Plus lub Enterprise Managera.
##### Metoda 1: SQL*Plus
```
SELECT snap_id, begin_interval_time, end_interval_time
FROM dba_hist_snapshot
ORDER BY snap_id DESC;
```
Po uzyskaniu identyfikatorów migawki (snap_id), generujemy raport:
```
@$ORACLE_HOME/rdbms/admin/awrrpt.sql
```
Następnie podajemy:
* Format raportu (HTML/TEXT).
* Zakres czasu (początkowa i końcowa migawka).
* Nazwę pliku wynikowego.

#### Metoda 2: Enterprise Manager (OEM)
* Logujemy się do Oracle Enterprise Manager.
* Przechodzimy do zakładki Performance → AWR.
* Wybieramy zakres czasu i generujemy raport.


### Analiza raportu AWR pod kątem zapytań SQL
* A. Top 10 SQL by Elapsed Time - Pokazuje najwolniejsze zapytania pod względem czasu wykonania.
  * Wartość Elapsed Time (s) wskazuje całkowity czas wykonania SQL.
  * Executions oznacza liczbę wywołań

* B. Top 10 SQL by CPU Time - pokazuje zapytania, które zużywają najwięcej CPU.
  * Jeśli jedno zapytanie zajmuje 80% CPU, należy sprawdzić jego plan wykonania i indeksy.
  *  Możliwe optymalizacje: indeksy, restrukturyzacja zapytania, zmiana algorytmów sortowania.

* C. Top 10 SQL by I/O Wait Time -nPokazuje zapytania z największymi opóźnieniami na operacjach I/O.
  * Jeśli zapytanie często wykonuje operacje FULL TABLE SCAN, warto dodać indeksy.
  * Jeśli zapytanie często pobiera duże ilości danych, warto zastosować partycjonowanie tabel.

* D. SQL Ordered by Buffer Gets - Pokazuje zapytania zużywające najwięcej operacji odczytu z pamięci (buffer cache).
  * Jeśli zapytanie często pobiera te same dane, można zastosować caching (Materialized Views, Result Cache).
  * Jeśli wartości są odczytywane w sposób nieefektywny, warto sprawdzić statystyki tabel i indeksów.

```
awr_report.sql
-- Get AWR reports: last day and diffs for 2 dayes
set serveroutput on
alter session set nls_date_format='YYYYMMDD';

column day_before new_value day_before noprint
select to_char((to_date('&1')-1)) as day_before from dual;

column db_id new_value db_id noprint
column inst_id new_value inst_id noprint
column prev_min_id new_value prev_min_id noprint
column prev_max_id new_value prev_max_id noprint

select
min(instance_number)  as inst_id,
min(dbid)    as db_id,
min(snap_id) as prev_min_id,
max(snap_id) as prev_max_id
from sys.wrm$_snapshot where trunc(end_interval_time)=to_date('&day_before');


column cur_min_id new_value cur_min_id noprint
column cur_max_id new_value cur_max_id noprint

select
min(snap_id) as cur_min_id,
max(snap_id) as cur_max_id
from sys.wrm$_snapshot where trunc(end_interval_time)=to_date('&1');

spool tmp_awr.sql
set linesize 300
set echo      off
set term      off
set heading   off
set feedback  off
set verify    off
exec dbms_output.put_line('set echo      off');
exec dbms_output.put_line('set term      off');
exec dbms_output.put_line('set heading   off');
exec dbms_output.put_line('set feedback  off');
exec dbms_output.put_line('set verify    off');
exec dbms_output.put_line('set linesize  1500');
exec dbms_output.put_line('set termout   on');

exec dbms_output.put_line('spool dip_&1..html');
exec dbms_output.put_line('select output from table(DBMS_WORKLOAD_REPOSITORY.awr_report_html(&db_id, &inst_id, &cur_min_id, &cur_max_id));');
exec dbms_output.put_line('spool off');


exec dbms_output.put_line('spool dip_&1._&day_before..html');
exec dbms_output.put_line('select output from table(DBMS_WORKLOAD_REPOSITORY.awr_diff_report_html(&db_id, &inst_id, &cur_min_id, &cur_max_id, &db_id, &inst_id, &prev_min_id, &prev_max_id));');
exec dbms_output.put_line('spool off');

exec dbms_output.put_line('set heading  on');
exec dbms_output.put_line('set verify   on');
exec dbms_output.put_line('set term     on');
exec dbms_output.put_line('set feedback on');
spool off

@tmp_awr.sql


```