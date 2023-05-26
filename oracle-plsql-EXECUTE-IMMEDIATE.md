```
DECLARE
  sql_stmt VARCHAR2(100);
  v_zip VARCHAR2(5) := '&sv_zip';
  v_total_rows NUMBER;
BEGIN
  sql_stmt :=
  'CREATE TABLE my_student AS '||
  'SELECT * FROM student WHERE zip = :zip';
  EXECUTE IMMEDIATE sql_stmt USING v_zip;
  -- Select total number of records from the newly created table
  -- and display the results on the screen
  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM my_student'
  INTO v_total_rows;
  DBMS_OUTPUT.PUT_LINE ('Table my_student has '||
  v_total_rows||' rows for zip code '||v_zip);
END;
```