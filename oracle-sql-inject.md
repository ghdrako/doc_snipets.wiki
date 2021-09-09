### Bind arguments


### DBMS_ASSERT(10g) package to sanitize the user inputs. 

The DBMS_ASSERT package is owned by SYS and contains seven subprograms.

Subprograms | Description
--- | ---
ENQUOTE_LITERAL function | Encloses a string literal within single quotes
ENQUOTE_NAME function | Encloses the input string in double quotes
NOOP functions | Overloaded function returns the value without any checking; does no operation
QUALIFIED_SQL_NAME function | Verifies that the input string is a qualified SQL name
SCHEMA_NAME function | Verifies that the input string is an existing schema name
SIMPLE_SQL_NAME function | Verifies that the input string is a simple SQL name
SQL_OBJECT_NAME function | Verifies that the input parameter string is a qualiied SQL identiier of an existing SQL object

Example
```
SELECT DBMS_ASSERT.ENQUOTE_LITERAL('KING') FROM DUAL;
'KING'
SELECT DBMS_ASSERT.ENQUOTE_NAME('KING') FROM DUAL;
"KING"
SELECT DBMS_ASSERT.SCHEMA_NAME('PLSQL') from dual;
ORA-44001: invalid schema ...


```


 Make use of DBMS_ASSERT speciic exceptions to identify the actual exception
raised by the bad inputs. The exceptions ORA44001 to ORA44004 are the
DBMS_ASSERT exceptions:
- ORA44001 stands for sys.dbms_assert.INVALID_SCHEMA_NAME
- ORA44003 stands for sys.dbms_assert.INVALID_SQL_NAME
- ORA44002 stands for sys.dbms_assert.INVALID_OBJECT_NAME
- ORA44004 stands for sys.dbms_assert.QUALIFIED_SQL_NAME