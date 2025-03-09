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