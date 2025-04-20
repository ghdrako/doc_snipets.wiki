rman backup:
* data files, 
* control files,
* server parameter files, 
* archived redo log files, and 
* RMAN backups of these files.
Rman don't backup 
* network configuration files, 
* password files,  
* the block change tracking file, and 
* the contents of the Oracle home directory
* external tables or the BFILE  data type, store data in files other than those in the preceding list.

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

#### Marking Backups as Available or Unavailable
If one or more specific backups are unavailable because of a temporary condition, such as a disk drive that is temporarily offline or a tape stored offsite, then you can mark those backups as unavailable. Oracle Recovery Manager (RMAN) does not use unavailable backups to restore or recover data.
Backups stored in the fast recovery area cannot be marked as unavailable.
RMAN keeps the record of unavailable backups in the RMAN repository and does not delete backups listed as unavailable when you delete expired backups. If the unavailable backups become accessible again, then you can mark them as available.

```
CROSSCHECK BACKUP; -- optional provides RMAN with up-to-date information about which backups are expired.
LIST BACKUP SUMMARY;
CHANGE BACKUPSET 4 UNAVAILABLE;
CHANGE BACKUPSET 4 AVAILABLE;
```
#### Deleting Obsolete Backups
Obsolete means no longer needed by the configured retention policy. If you use a fast recovery area as your only disk-based backup destination, then you never have to delete obsolete backups from disk. The fast recovery area keeps files as specified by the retention policy, and deletes them only when space is needed.
```
DELETE OBSOLETE;
```
#### Monitoring Fast Recovery Area Space Usage
It is important to monitor space usage in the fast recovery area to ensure that it is large enough to contain backups and other recovery-related files. Oracle Database provides two views to monitor fast recovery area space usage, V$RECOVERY_FILE_DEST and V$RECOVERY_AREA_USAGE.
Use the V$RECOVERY_FILE_DEST view to obtain the following information about the fast recovery area: total number of files, current location, disk quota, space in use, and space reclaimable by deleting files.
The space details are in bytes.
Querying V$RECOVERY_FILE_DEST produces the following output.
```
SELECT * FROM V$RECOVERY_FILE_DEST;
```
The V$RECOVERY_AREA_USAGE view contains the percentage of disk quota used by different type of files, and the percentage of space that can be reclaimed by deleting files that are obsolete, redundant, or backed up to tape.
Querying the V$RECOVER_AREA_USAGE view produces the following output.
```
SELECT * FROM V$RECOVERY_AREA_USAGE;
```
#### Performing Oracle Advised Recovery
Recovery Advisor, which is an Oracle Database feature that automatically diagnoses data failures, determines and presents appropriate repair options, and performs repairs if requested by the user. By providing a centralized tool for automated data repair, Data Recovery Advisor improves the manageability and reliability of an Oracle database.

You can use following RMAN commands to diagnose and repair data failures for the Oracle Database
* ``LIST FAILURE`` Use this command to view problem statements for failures and the effect of these failures on database operations. Each failure is identified by a failure number.
* ``ADVISE FAILURE`` Use this command to view repair options, including both automated and manual repair options.
* ``REPAIR FAILURE`` Use this command to automatically repair failures listed by the most recent ADVISE FAILURE command.
```
LIST FAILURE;
VALIDATE DATABASE; -- optional
ADVISE FAILURE;
REPAIR FAILURE;
```

#### Restoring and Recovering the Database
This example assumes that you are restoring and recovering your database after the loss of one or more data files, but you still have a usable server parameter file and control file.
```
SHUTDOWN IMMEDIATE;
STARTUP MOUNTn
RESTORE DATABASE;
RECOVER DATABASE;
ALTER DATABASE OPEN;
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