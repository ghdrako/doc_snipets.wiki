In Oracle Database, a directory is a database object that serves as a pointer to a physical directory on the server’s file system. It's mainly used for file operations like reading from or writing to external files via Oracle features such as:
* External tables
* Data Pump (import/export)
* UTL_FILE package

#### Create directory
```
CREATE OR REPLACE DIRECTORY my_dir AS '/path/to/your/folder';
```
#### Granting Permissions
```
GRANT READ, WRITE ON DIRECTORY my_dir TO your_user;
```

#### Use Case: UTL_FILE
```
DECLARE
  f UTL_FILE.FILE_TYPE;
BEGIN
  f := UTL_FILE.FOPEN('MY_DIR', 'test.txt', 'W');
  UTL_FILE.PUT_LINE(f, 'Hello, Oracle directory!');
  UTL_FILE.FCLOSE(f);
END;
```

#### Notes
* The OS path must already exist and be accessible by the Oracle user (the system-level user that runs the Oracle DB).
* Directories are database objects — you can see them using:
```
SELECT * FROM ALL_DIRECTORIES;
SELECT * FROM USER_DIRECTORIES;
SELECT * FROM DBA_DIRECTORIES;
```
### Uprawnienia
```
SELECT * 
FROM DBA_TAB_PRIVS 
WHERE TABLE_NAME IN (SELECT DIRECTORY_NAME FROM DBA_DIRECTORIES);
```