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

RMAN reports a message in ``V$RMAN_OUTPUT``  and in the output to the interactive session or log file when channel failover occurs.

Oracle rozróżnia następujące typy błędów w związku z tworzeniem kopii zapasowych i odzyskiwaniem:
* Media Failure‌
* Database Instance Failure
* Statement Failure
* Process Failure
* User Error

Złota zasada tworzenia kopii zapasowych i odzyskiwania Kompletny zestaw plików umożliwiający przywrócenie bazy danych nazywa się zestawem redundancyjnym. Na nośniku zewnętrznym musi znajdować się co najmniej jeden zestaw redundantny. W tym kontekście nie należy zapominać, że zestaw ten zawiera nie tylko pliki dziennika tabel, kontroli i redo, ale także SPFILE. Wykonaj również kopię zapasową pliku alertów. Mimo że nie jest on bezpośrednio wymagany do przywrócenia bazy danych, zawiera informacje niezbędne w niektórych scenariuszach odzyskiwania danych. Wykonaj również kopię zapasową plików sqlnet.ora, listener.ora i tnsnames.ora.
Przydatny jest również numer identyfikacyjny bazy danych (DBID). Jeśli w momencie odzyskiwania nie ma dostępu do katalogu odzyskiwania, numer ten może okazać się na wagę złota. Identyfikator DBID można ustalić za pomocą zapytania SQL.
```
SQL> SELECT dbid FROM v$database;
      DBID
----------
1420272361
```
Utrata plików kontrolnych lub plików dziennika redo online jest bardzo poważna, ponieważ przywrócenie bazy danych może być trudne. Utwórz co najmniej dwie kopie plików kontrolnych i zapisz je w różnych katalogach lub systemach plików. Postępuj analogicznie z plikami dziennika redo online.

Odzyskiwanie danych po awarii po poleceniu SHUTDOWNABORT może zająć dużo czasu w przypadku baz danych o dużej liczbie transakcji, opóźniając ich uruchomienie. Parametr FAST_START_MTTR_TARGET można wykorzystać do ustawienia maksymalnego czasu odzyskiwania po awarii. Co 30 sekund Oracle dokonuje ponownej oceny średniego czasu odzyskiwania po awarii, znanego również jako średni czas odzyskiwania (MTTR), i zmienia zachowanie bazy danych w celu osiągnięcia wartości docelowej. Szacowana wartość jest przechowywana w widoku V$INSTANCE_RECOVERY‌.
```
SQL> SELECT estimated_mttr, target_mttr
  2  FROM v$instance_recovery;
ESTIMATED_MTTR TARGET_MTTR
-------------- -----------
            15           60
```
### Backup
Kopie zapasowe można tworzyć na dysku lub bezpośrednio na taśmie za pośrednictwem biblioteki Media Management Library (MML). Biblioteki zarządzania multimediami są dostępne między innymi dla programów Tivoli Storage Manager, Netbackup i Legato Networker.

Recovery Manager RMAN może być obsługiwany za pomocą repozytorium, zwanego także katalogiem RMAN. Zasadniczo wszystkie wymagane informacje i parametry konfiguracji znajdują się w pliku kontrolnym bazy danych, której kopię zapasową należy utworzyć. Repozytorium może również przechowywać dłuższą historię i skrypty RMAN. W większych środowiskach, w których trzeba wykonać kopię zapasową wielu baz danych, istotne jest użycie katalogu RMAN.

#### Tworzenie RMAN Recovery Catalog
Wybierz bazę danych dla katalogu odzyskiwania. Katalog można w zasadzie umieścić w dowolnej bazie danych; Zaleca się jednak korzystanie z bazy danych przeznaczonej do tego celu.
```
SQL> CREATE TABLESPACE rman
  2  DATAFILE '/opt/oracle/oradata/DOAG/rman01.dbf'
  3  SIZE 20M
  4  AUTOEXTEND ON NEXT 20M
  5  EXTENT MANAGEMENT LOCAL
  6  SEGMENT SPACE MANAGEMENT AUTO;
SQL> CREATE USER rman
  2  IDENTIFIED BY rman
  3  DEFAULT TABLESPACE rman
  4  QUOTA UNLIMITED ON rman;
```
Uruchom klienta RMAN, aby utworzyć katalog. Katalog  zawsze powinien być tworzony przy użyciu najwyższej wersji klienta RMAN.
```
$ rman
CONNECT CATALOG rman/rman@rman
```
Przed pierwszym użyciem należy zarejestrować bazę danych docelową. Aby to zrobić należy połączyć się z katalogiem i docelową bazą danych. Aby sprawdzić, czy rejestracja zakończyła się powodzeniem, możesz użyć polecenia REPORT SCHEMA.
```
rman target sys/manager@MITP catalog rman/rman@RMAN
RMAN> REGISTER DATABASE
RMAN> REPORT SCHEMA;
```
W razie potrzeby Recovery Manager automatycznie synchronizuje katalog odzyskiwania z docelową bazą danych. Polecenia takie jak BACKUP, COPY lub DELETE lub zmiana parametrów konfiguracji powodują automatyczną synchronizację. Synchronizację ręczną można wykonać w dowolnym momencie za pomocą polecenia RESYNCCATALOG.
#### Konfiguracja RMAN
RMAN> SHOW ALL;

Włączenie automatycznego tworzenia kopii zapasowej pliku kontrolnego oznacza, że ​​za każdym razem, gdy tworzona jest kopia zapasowa pliku kontrolnego, obszaru tabeli systemowej lub pliku danych o numerze jeden, wykonywana jest automatyczna kopia zapasowa pliku kontrolnego i pliku SPFILE. 
```
RMAN> CONFIGURE CONTROLFILE AUTOBACKUP ON;  
```
Dla każdej operacji tworzenia kopii zapasowej i przywracania należy określić co najmniej jeden kanał. Od wersji 9i istnieje możliwość konfiguracji kanałów automatycznych. Ale kanały automatyczne można także nadpisać w skrypcie. Oprócz typu, przy definiowaniu kanału konieczne jest określenie formatu nazw plików kopii zapasowej. Poniższy przykład konfiguruje automatyczny kanał typu DISK.
```
RMAN> CONFIGURE CHANNEL DEVICE TYPE DISK
2> FORMAT='/opt/oracle/backup/MITP/%U';
```
```
RMAN> BACKUP INCREMENTAL LEVEL 0 DATABASE;
```
Za pomocą polecenia BACKUPDATABASE Recovery Manager wykonał pełną kopię zapasową bazy danych, łącznie z plikiem kontrolnym i SPFILE. Ponieważ nie określono żadnych innych opcji, RMAN użył kanału automatycznego. Następujący fragment kopii zapasowej znajduje się w katalogu kopii zapasowych:`MITP_14_1022685205_0euf9s0l_1_1_MITP.bck` 
Podczas tworzenia kopii zapasowej bazy danych można również wykonać kopię zapasową plików archivelog. Polecenie do tego celu to BACKUPDATABASEPLUSARCHIVELOG. Jeżeli użyjesz dodatku DELETEINPUT, kopie zapasowe zarchiwizowanych plików dziennika redo zostaną usunięte z katalogu archiwum, dzięki czemu zwolni się miejsce na przyszłe pliki. 
Wildcard | Beschreibung
--- | ---
%d | Name der Datenbank
%s | Nummer des Backup-Sets
%p | Nummer des Backup Piece
%t | Timestamp des Backup-Sets als 4-Byte-Wert
%u8 | Zeichen langer Name aus Backup-Set und Zeit
%U | Zusammengesetztes eindeutiges Format %u_%p_%c
#### Backing Up a Database
```
rman
RMAN> CONNECT TARGET /
RMAN> BACKUP DATABASE PLUS ARCHIVELOG;
```

```
DEVICE TYPE sbt  
ARCHIVELOG LIKE '/disk%arc%'  
DELETE ALL INPUT;
```

When backing up Oracle Database files to disk, the logical block size of the files must be an even multiple of the physical block size of the destination device. For example, a disk device with a block size of 2 KB can only be used as a destination for backups of Oracle files with logical block sizes of 2 KB, 4 KB, 6 KB and so on.


#### Incremental Backups
An incremental backup at level 0 is identical in content to a FULL  backup, but unlike a full backup the level 0 backup is a part of the incremental backup strategy.A level 1 backup copies only changed blocks. A level 1 incremental backup is either differential or CUMULATIVE . If cumulative, RMAN backs up all blocks changed since the most recent level 0 backup. If differential, RMAN backs up blocks updated since the most recent level 0 or level 1 incremental backup. You can apply a level 1 backup of a standby database to a level 0 backup of a primary database, and also apply a level 1 backup of a primary database to a level 0 backup of a standby database.

Incremental backups at level 0 can be either **backup sets** or **image** copies, but incremental backups at level 1 can only be **backup sets**.


The database performs checks when attempting to create a level 1 incremental backup to ensure that the incremental backup is usable by a subsequent RECOVER  command.

You can improve incremental backup performance by enabling **block change tracking  on a primary or standby database**. In this case, RMAN keeps a record of which blocks have changed in the block change tracking file.

* level 0

```
BACKUP  
  INCREMENTAL LEVEL 0  
  DATABASE
```
* differential incremental backup
```
BACKUP  
  INCREMENTAL LEVEL 1 
  TABLESPACE SYSTEM, tools;
```
* cumulative incremental backup
```
BACKUP  
  INCREMENTAL LEVEL 1 CUMULATIVE  
  TABLESPACE users;
```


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

#### RMAN Restore
By default, RESTORE  chooses the most recent backup set or file copy, that is, the file copy or backup set that needs the least media recovery. RMAN only restores backups created on the same type of channels allocated by the RESTORE  command.

If you do not manually allocate channels, then RMAN allocates all automatic channels that it possibly needs, subject to any restrictions imposed by the DEVICE TYPE  option.

If data file names are symbolic links, then the control file stores the file names of the link files but RMAN performs I/O on the data files pointed to by the link files. If a link file is lost and you restore a data file without re-creating the symbolic link, then RMAN restores the data file to the location of the link file rather than to the location pointed to by the link file.

To restore files to a nondefault location, use SETNEWNAME  commands to rename the restored files and then use a SWITCH  command to make the restored files current. If you do not issue SWITCH  commands, then RMAN considers the restored files as valid copies for use in future restore operations.

If you use RMAN in a Data Guard environment, then RMAN transparently converts primary control files to standby control files and vice versa. RMAN automatically updates file names for data files, online redo logs, standby redo logs, and temp files when you issue RESTORE  and RECOVER . The recovery catalog always contains the correct information about the backup file names for each database.

#### Example Restoring Data Files on the Primary Database 
Using the StandbyThis example restores the data file users.dbf  that was lost on the primary database by restoring it, over the network, from the standby database: 
```
RESTORE DATAFILE '/oradata/files/users.dbf'          
FROM SERVICE standby_tns          
SECTION SIZE 200M          
USING COMPRESSED BACKUPSET;
```
The service name of the remote database that contains the data file to be restored is standby_tns . The SECTION SIZE  clause indicates that the data file is restored using multisection backup sets. The USING COMPRESSED BACKUPSET  clause specifies that the backup sets are compressed using the default compression algorithm that is configured for RMAN.Example


### Block Media Recovery (BMR) 
Funkcja Block Media Recovery (BMR)  została wprowadzona w Oracle 9i. Stosuje się go w przypadku, gdy pewna liczba bloków danych jest nieużyteczna. Zaletą tej metody jest to, że nie ma potrzeby wyłączania przestrzeni tabel ani plików. Użytkownicy baz danych mogą kontynuować pracę bez ograniczeń, pod warunkiem, że nie zażądają żadnego z wadliwych bloków. W międzyczasie możliwe będzie przywrócenie uszkodzonych bloków.

#### Example Recovering All Block Corruption in the Database
Typically, block corruption is reported in the following locations:
* Results of the LIST FAILURE, VALIDATE, or BACKUP ... VALIDATE command
* The V$DATABASE_BLOCK_CORRUPTION view
* Error messages in standard output
* The alert log
* User trace files
* Results of the SQL commands ANALYZE TABLE and ANALYZE INDEX
* Results of the DBVERIFY utility
* Third-party media management output
```
SELECT NAME, VALUE FROM V$DIAG_INFO;
```

This example runs a backup validation to populate the V$DATABASE_BLOCK_CORRUPTION  view, then recovers any corrupt blocks recorded in the view. Sample output is included for both commands.


* Recovering All Blocks in V$DATABASE_BLOCK_CORRUPTION
```
RMAN>SHOW All # confirm that the appropriate channels are preconfigured.
RMAN>VALIDATE DATABASE
RMAN>RECOVER CORRUPTION LIST;
```
* using  Data Recovery Advisor
```
LIST FAILURE;
ADVISE FAILURE;
REPAIR FAILURE; #
REPAIR FAILURE USING ADVISE OPTION 2; #  repair actions only for a particular failure if muliple
```
Or Recovering Individual Blocks Using the RECOVER...BLOCK Command
```
SELECT NAME, VALUE FROM  V$DIAG_INFO; -- locate trace files and the alert log to obtain the data file numbers and block numbers of the corrupted blocks.
RECOVER 
  DATAFILE 8 BLOCK 13 
  DATAFILE 2 BLOCK 19;
```
Restrict using backups
```
RECOVER 
  DATAFILE 8 BLOCK 13 
  DATAFILE 2 BLOCK 199
  FROM TAG mondayam;
```
You could use the ``FROM BACKUPSET`` option to restrict the type of backup that RMAN searches, or the ``EXCLUDE FLASHBACK LOG`` option to restrict RMAN from searching the flashback logs.


This example runs a backup validation to populate the V$DATABASE_BLOCK_CORRUPTION  view, then recovers any corrupt blocks recorded in the view. Sample output is included for both commands.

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