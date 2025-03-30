
```
select value from v$parameter where name = 'db_block_size';

show parameter db_block_s
```
SHOW PARAMETER adds % to the front and back.

“Normal” accounts are not granted access to the V$ performance views by default. 
You’ll have to grant select on V$PARAMETER to SCOTT.
```
$ sqlplus / as sysdba 
SQL> alter session set container=PDB1;
SQL> grant select on sys.v_$parameter to scott;
```
#### init.ora
```
control_files='/opt/oracle/oradata/CDB/control01.ctl' 
db_block_size=8192 
db_name='CDB' In
```
The parameter file is used at the very least to get the name of the database and the location of the control files. The control files tell Oracle the location of every other file, so they are very important to the “bootstrap” process that starts the instance.

The naming convention for this file by default is 
* init$ORACLE_SID.ora (UNIX/Linux environment variable) 
* init%ORACLE_SID%.ora (Windows environment variable)

Location
* $ORACLE_HOME/dbs (UNIX/Linux) 
* %ORACLE_HOME%\DATABASE (Windows)

### Server Parameter Files (SPFILEs)
* SPFILE is always stored on the database server; the SPFILE must exist on the server machine itself and can’t be located on the client machine.

* The ALTER SYSTEM command lets you write values directly into the SPFILE. Administrators no longer have to find and maintain all of the parameter files by hand.

The naming convention for this file by default is 
* $ORACLE_HOME/dbs/spfile$ORACLE_SID.ora (UNIX/Linux environment variable) * * * *%ORACLE_HOME/database/spfile%ORACLE_SID%.ora (Windows environment variable)
