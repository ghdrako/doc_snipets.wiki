```
select * from v$session_longops where time_remaining > 0;
SELECT * FROM v$sql_monitor WHERE status = 'EXECUTING'; -- dla Enterprise Edition
```