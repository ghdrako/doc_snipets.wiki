### SQL Tunning Advisor
SQL Tuning Advisor can be run on individual SQL statements or SQL tuning sets. SQL Tuning Advisor requires a separate license as part of the Oracle Database Tuning Pack.

The ``USER_ADVISOR_TASKS`` and ``V$ADVISOR_PROGRESS`` data dictionary views can be queried to monitor the progress of a SQL Tuning Advisor task.

Creating and Executing a SQL Tuning Advisor Task in SQL*Plus
```
DECLARE
  sqlstmt   CLOB;
  taskname  VARCHAR2(30);
BEGIN
  sqlstmt  :=    'select r.region,s.totalsales from sales s, regions r where

                 s.region_no = r.region_no group by r.region_no';

  taskname :=    DBMS_SQLTUNE.CREATE_TUNING_TASK (

              sql_text    => sqlstmt,

              bind_list   => sql_binds(anydata.ConvertNumber(100)),
              user_name   => 'tfm',
              scope       => 'COMPREHENSIVE',
              time_limit  => 60,
              task_name   => 'totalsales_sql_sta_task',
              description => 'Individual Query - SQL Tuning Advisor Task');
END;
/

BEGIN DBMS_SQLTUNE.EXECUTE_TUNING_TASK(task_name=>'totalsales_sql_sta_task');
END;

/

SET LONGCHUNKSIZE 1500

SET LINESIZE 250

SELECT DBMS_SQLTUNE.REPORT_TUNING_TASK( 'totalsales_sql_sta_task' ) FROM DUAL;

```