### Record numbering with a SQLLoader using sequence
```
LOAD DATA
 INFILE *
APPEND
INTO TABLE emp
 FIELDS TERMINATED BY ","
 OPTIONALLY ENCLOSED BY '"'
 (<column_name>, <column_name> DATE "DD-Month-YYYY",
 <column_name> CHAR TERMINATED BY ':',
 <column_name> SEQUENCE(MAX,1))
```

### Generate externa table definition from ctl file
```
sqlldr scott/tiger control=c: emp\sqlldr02 log=c: emp\ddl_file.txt external_table=generate_only
```
### Logical record

Assembling Logical Records 
```
CONCATENATE CONCATENATE <number_of_physical_records> 
CONCATENATE 3 
CONTINUEIF CONTINUEIF THIS [PRESERVE] (start_position:end_position) = value 
CONTINUEIF THIS (1:2) = '%%'
CONTINUEIF THIS PRESERVE (1:2) = '%%' 
CONTINUEIF CONTINUEIF NEXT [PRESERVE] (start_position:end_position) = value 
CONTINUEIF NEXT (1:2) = '%%'
CONTINUEIF NEXT PRESERVE (1:2) = '%%' 
CONTINUEIF CONTINUEIF LAST (start_position:end_position) = value 
-- Tests against the last non-blank character.
-- Allows only a single character for the test 

PRESERVE Preserves the CONTINUEIF characters 
```

### Decimal separator
```
"TO_NUMBER(:MyVariable, '9999999999D999999', 'NLS_NUMERIC_CHARACTERS = ''.,''')"
```
or 
```
set NLS_NUMERIC_CHARACTERS=,. 
```
!!! NOTE nie zadziala bo sqlldr bedzie mial inna sesje
ALTER SESSION SET NLS_NUMERIC_CHARACTERS = ",."


### Load zip file
```
$ mknod named_pipe.dat p 
$gzip -dc myfile.gz > named_pipe.dat & sqlldr control=x.ctl 
```
where ``x.ctl`` uses "named_pipe.dat" as the source data 
```
$ mknod npipe p
$ gunzip -c < ascii_file.txt.gz > npipe &
$ sqlldr scott/tiger data=npipe
```


### Error exit codes

* https://thinktibits.blogspot.com/2011/03/sql-loader-automation-exit-codes.html



  | Unix | Windows
-- | -- | --
Successful   Execution | 0 | 0
An unrecoverable   failure has happened | 1 | 3
At least one row   got rejected | 2 | 2
Any O/S specific   Errors | 3 | 4

To read this exit code and handle it in windows, the following batch script can be used:
```
---------------begin script ------------------------------
sqlldr userid/pwd CONTROL=load.ctl log=load.log
if errorlevel 0 echo SQL*Loader execution successful
if errorlevel 2 echo SQL*Loader got executed, but atleast some rows got rejected, check the log file.
if errorlevel 3 echo SQL*Loader encountered an unrecoverable failure,check the logfile for more details
if errorlevel 4 echo SQL*Loader execution encountered OS Specific Error
---------------end script ------------------------------
```

In Oracle 11GR2 the codes are as follows:
```
EX_SUCC 0
EX_FAIL 1
EX_WARN 2
EX_FTL 4
```
http://docs.oracle.com/cd/E14072_01/server.112/e10701/ldr_params.htm

Also, errorlevels should be tested in descending order:

http://support.microsoft.com/kb/39585