```
select * from v$session_longops where time_remaining > 0;
SELECT * FROM v$sql_monitor WHERE status = 'EXECUTING'; -- dla Enterprise Edition wersji 11g (z opcją monitoring) i pełniej od 12c+
```
* ROWS_PROCESSED - ile rekordow przetworzyl


-- ile zostalo do zakoczenia 
```
SELECT 
    sql_id,
    operation_name,
    sofar,
    totalwork,
    ROUND((sofar / NULLIF(totalwork, 0)) * 100, 2) AS percent_done,
    start_time,
    last_update_time
FROM v$sql_plan_monitor
WHERE status = 'EXECUTING';
```

* sofar – ile już zrobiono
* totalwork – ile Oracle oszacował jako całość
* percent_done – ile % już wykonano

Oracle nie zawsze wypełnia totalwork – tylko dla niektórych typów operacji (np. TABLE SCAN, INSERT, HASH JOIN).

Aby V$SQL_MONITOR działał:
* Musi być włączony SQL Monitoring (automatycznie przy dużych zapytaniach lub wymuszony hintem MONITOR).
* Masz licencję Oracle Enterprise Edition z Tuning Pack? → Wtedy masz pełne wsparcie.