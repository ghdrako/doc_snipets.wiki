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