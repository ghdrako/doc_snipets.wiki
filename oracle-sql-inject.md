DBMS_ASSERT(10g) package to sanitize the user inputs. 

The DBMS_ASSERT package is owned by SYS and contains seven subprograms.

Subprograms | Description
--- | ---
ENQUOTE_LITERAL function | Encloses a string literal within single quotes
ENQUOTE_NAME function | Encloses the input string in double quotes
NOOP functions | Overloaded function returns the value without any checking; does no operation
QUALIFIED_SQL_NAME function | Veriies that the input string is a qualiied SQL name
SCHEMA_NAME function | Verifies that the input string is an existing schema name
SIMPLE_SQL_NAME function | Verifies that the input string is a simple SQL name
SQL_OBJECT_NAME function | Verifies that the input parameter string is a qualiied SQL identiier of an existing SQL object