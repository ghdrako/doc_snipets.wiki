
Tworzymy zapytanie w schedulerze i nie musiemy czekacz na wykonanie - klient sie wylaczy zerwie polacenie
```
BEGIN
  DBMS_SCHEDULER.create_job (
    job_name        => 'CREATE_TABLE_JOB',
    job_type        => 'PLSQL_BLOCK',
    job_action      => 'BEGIN EXECUTE IMMEDIATE ''CREATE TABLE my_table AS SELECT * FROM big_table''; END;',
    enabled         => TRUE
  );
END;
/
```