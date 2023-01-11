logging

```
create or replace PROCEDURE LOG_ACTION
(action_message IN logging.action_message%TYPE,
code_location IN logging.code_location%TYPE)
IS
    PRAGMA AUTONOMOUS_TRANSACTION;

    err_num NUMBER;
    err_msg VARCHAR2(100);
BEGIN
    INSERT INTO LOGGING
           (EVENT_DATE
          , action_message
          , code_location
           )
    VALUES
          (SYSDATE
         , action_message
         , code_location
          );
    COMMIT;
EXCEPTION
    WHEN OTHERS THEN
        err_num := SQLCODE;
        err_msg := SUBSTR(SQLERRM, 1, 100);
        EMERGENCY_OUTPUT(err_num, err_msg,DBMS_UTILITY.FORMAT_CALL_STACK);
        ROLLBACK;
END;
```




```

WHEN INVALID_CURSOR THEN
    LOGGINGPACKAGE.LOG_ACTION('process_project_data','INVALID_CURSOR');
    ROLLBACK;
WHEN NO_DATA_FOUND THEN -- catches all 'no data found' errors
    loggingPackage.LOG_ACTION(('Ouch', 'we hit an exception');
    ROLLBACK;
WHEN OTHERS THEN -- handles all other errors
   err_num := SQLCODE;
   err_msg := SUBSTR(SQLERRM, 1, 100);
   callstack_msg := DBMS_UTILITY.FORMAT_CALL_STACK;
   loggingPackage.LOG_ACTION('We hit a general exception error number
- '
|| ' ' || err_num || ' Error message: ' || err_msg,
'update_employees'
|| ' Callstack message: ' || callstack_msg);
   ROLLBACK;