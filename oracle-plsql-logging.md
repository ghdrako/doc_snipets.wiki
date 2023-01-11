logging
```
CREATE TABLE LOGGING (
Logging_ID NUMBER GENERATED ALWAYS AS IDENTITY,
EVENT_DATE TIMESTAMP NOT NULL,
ACTION_MESSAGE VARCHAR2(255),
CODE_LOCATION VARCHAR2(255)
);
COMMIT;
```
```
create or replace PACKAGE loggingPackage
AS
PROCEDURE LOG_ACTION(
action_message IN VARCHAR2, code_location IN VARCHAR2);
END loggingPackage;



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
CREATE OR REPLACE DIRECTORY EXT_DIR AS '/emergency_dir';
CREATE OR REPLACE PROCEDURE EMERGENCY_OUTPUT(err_num IN NUMBER,
err_msg IN VARCHAR2, call_stack IN VARCHAR2)
AS
    output_file UTL_FILE.FILE_TYPE;
BEGIN
   output_file := UTL_FILE.FOPEN('EXT_DIR', 'emergency.txt' , 'A');
   IF UTL_FILE.IS_OPEN(output_file) THEN
       UTL_FILE.PUT_LINE(output_file, SYSTIMESTAMP || ' A platform issue may have occurred - error number - ' || err_num || ' Error message:
' || err_msg || ' Callstack message: ' || call_stack);
   END IF;
   IF UTL_FILE.IS_OPEN(output_file) THEN
       UTL_FILE.FCLOSE(output_file);
   END IF;
END;
````
In order for PL/SQL code to be able to write to a file in the emergency_dir
directory, the directory ownership has to change from root to racle. 
```
BEGIN
loggingPackage.LOG_ACTION('A log message', 'Trouble at mill');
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
````

``FORMAT_CALL_STACK`` function from the ``DBMS_UTILITY`` package - recording where in the code the exception occurs.

