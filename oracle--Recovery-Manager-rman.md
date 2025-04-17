rman


### Lokalizacja backup-ow
Jesli RMAN korzysta z parametru `DB_RECOVERY_FILE_DEST` - W takim przypadku backup trafi do Fast Recovery Area (FRA), czyli do lokalizacji określonej parametrem:
```
SHOW PARAMETER db_recovery_file_dest;
```
Przykład:
```
NAME                             TYPE        VALUE
------------------------------   ----------  ----------------------------
db_recovery_file_dest            string      /u01/app/oracle/fast_recovery_area
db_recovery_file_dest_size       big integer 100G
```
Backupy wtedy trafią np. do:
```
/u01/app/oracle/fast_recovery_area/ORCL/backupset/...
```
RMAN automatycznie zarządza przestrzenią i strukturą katalogów w FRA.
### Displaying Backups Stored in the RMAN Repository Use
```
LIST BACKUP SUMMARY;
LIST BACKUP OF DATAFILE 3;
LIST COPY OF DATAFILE '/orcl/oradata/trgt/system01.dbf'; 
LIST BACKUP BY FILE; -- display backups sorted by the type of database file


```

#### Gdzie RMAN przechowuje backupy
```
LIST BACKUP;
```
Albo dokładniej:
```
REPORT OBSOLETE;
```
lub w SQL:
```
SELECT HANDLE FROM V$BACKUP_PIECE;
```
### Validating Backups and Testing Your Backup Strategy
```
VALIDATE DATAFILE '/ora112/oradata/users_02.dbf';

```
#### Validating Backups for Restore Operations
```
RESTORE VALIDATE DATABASE; -- determine if the whole database can be restored
RESTORE TABLESPACE example VALIDATE; -- determine if a datafile can be restored to a specified SCN
RESTORE DATAFILE 1 VALIDATE UNTIL SCN 23456; -- determine if a datafile can be restored to a specified SCN
```
#### Displaying Backup Reports
`V$RMAN_BACKUP_JOB_DETAILS` contains information about backup jobs run by RMAN. This view contains information such as the time taken for the backup, when a job started and finished, and what type of backup was performed, and the status of the backup job.
```
SELECT SESSION_KEY,INPUT_TYPE,STATUS,START_TIME,END_TIME,ELAPSED_Shrs 
FROM V$RMAN_BACKUP_JOB_DETAILS;
```
### Backup Management
Backup management includes deleting obsolete backups and performing periodic checks to ensure that backups are available and usable.
#### Cross-Checking Backups
```
LIST BACKUP SUMMARY;
CROSSCHECK BACKUPSET 1345;
CROSSCHECK DATAFILECOPY 1,5; -- cross-check the data files 1 and 5
CROSSCHECK BACKUP; -- crosscheck all backup sets maytake long time
CROSSCHECK BACKUPSET;
```
#### Deleting Expired Backups
Delete those backups that are listed as EXPIRED. Expired backups are those found to be inaccessible during a cross-check. No attempt is made to delete the files containing the backup from disk or tape; this action updates only the RMAN repository.
```
DELETE EXPIRED BACKUP;
```
### Uzycie rman-a

#### Skrypt shell
```
backup_rman.sh:

#!/bin/bash
export ORACLE_SID=ORCL
export ORACLE_HOME=/u01/app/oracle/product/19.0.0/dbhome_1
export PATH=$ORACLE_HOME/bin:$PATH

rman target / <<EOF
DELETE NOPROMPT BACKUP COMPLETED BEFORE 'SYSDATE-1/2';
BACKUP DATABASE PLUS ARCHIVELOG FORMAT '/ora/oradata/backup/db_%U.bkp';
DELETE NOPROMPT OBSOLETE;
EOF
```

```
0 2 * * * /home/oracle/scripts/backup_rman.sh >> /home/oracle/logs/backup_rman.log 2>&1
```

#### Alternatywy dla CRON-a:
* Oracle Scheduler – do planowania zadań bezpośrednio w bazie:
  * Możesz utworzyć job, który uruchamia backup RMAN lub skrypt shella z poziomu PL/SQL.
* Enterprise backup tools – jak:
  * Oracle Recovery Manager + Catalog + Grid Control (OEM)
  * Zewnętrzne systemy orkiestracji (Control-M, Tivoli, Rundeck)
* Systemy z GUI – Oracle Enterprise Manager (OEM) umożliwia planowanie i wizualne zarządzanie backupami RMAN.

#### uruchamianie skryptu RMAN z reki
```
rman target /
BACKUP DATABASE;
```