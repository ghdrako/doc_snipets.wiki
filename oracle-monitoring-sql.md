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