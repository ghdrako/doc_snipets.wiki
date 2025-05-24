#### Drop database
```
shutdown immediate;
startap restrict mount;
drop database;
```

#### Create databse
```
dbca -silent \
  -createDatabase \
  -templateName General_Purpose.dbc \
  -gdbname noCBM \
  -sid noCBM \
  -responseFile NO_VALUE \
  -characterSet AL32UTF8 \
  -sysPassword Oracle123 \
  -systemPassword Oracle123 \
  -createAsContainerDatabase false \
  -databaseType MULTIPURPOSE \
  -automaticMemoryManagement false \
  -memoryPercentage 30 \
  -storageType FS \
  -datafileDestination /u01/app/oracle/oradata \
  -redoLogFileSize 50 \
  -emConfiguration NONE
```

```
dbca -createDatabase -silent -responseFile /media/sf_staging/oradb-noncdb.rsp
-dbOptions
JSERVER:true,DV:false,APEX:false,OMS:false,SPATIAL:false,IMEDIA:false,ORACLE_
TEXT:false,CWMLITE:false -sampleSchema true
```