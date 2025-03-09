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

