### Oracle Database Scheduler (DBMS_SCHEDULER)

A built-in Oracle database feature used to schedule and manage jobs like:
* Running PL/SQL blocks
* Executing shell scripts
* Automating backups
* Scheduling batch processes

Key components:
* Jobs – units of work to run
* Schedules – define when jobs run
* Programs – define what the job does
* Job Classes & Windows – for grouping and resource management

```
BEGIN
  DBMS_SCHEDULER.create_job (
    job_name        => 'my_job',
    job_type        => 'PLSQL_BLOCK',
    job_action      => 'BEGIN my_procedure(); END;',
    start_date      => SYSTIMESTAMP,
    repeat_interval => 'FREQ=DAILY; BYHOUR=2',
    enabled         => TRUE
  );
END;
```

#### wyłączyć i włączyć Oracle Scheduler
Wyłączenie Oracle Scheduler:
```
EXEC DBMS_SCHEDULER.disable(name => 'SYS.SCHEDULER$_EVENT_QUEUE');
```
Lub, żeby globalnie zatrzymać wszystkie joby (scheduler jako cały mechanizm):
```
ALTER SYSTEM SET "_disable_scheduler" = TRUE SCOPE=MEMORY;
```
Uwaga: to ukryty parametr, używaj go ostrożnie – najlepiej tylko w testowym środowisku.

Alternatywnie (zalecane i bez ukrytych parametrów):
```
BEGIN
  DBMS_SCHEDULER.stop_job(job_name => 'job_name', force => TRUE);
END;
```
Ale to działa tylko na konkretne joby.