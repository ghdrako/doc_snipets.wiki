* https://www.ludovicocaldara.net/dba/dg23c-new-views/
* https://mallik034.blogspot.com/p/data-guard.html



![obraz](https://github.com/user-attachments/assets/3282a10c-b26f-4c69-a280-8379fa63e763)




The types of standby databases are as follows:
* Physical standby database
* Logical standby database
* Snapshot Standby Database A


Protection modes available in Oracle Data Guard
1. Maximum Protection
2. Maximum Availability
3. Maximum Performance

Show protection mode of primary database
```
SELECT PROTECTION_MODE FROM V$DATABASE;
```
Change protection mode
```
ALTER DATABASE SET STANDBY DATABASE TO MAXIMUM [PROTECTION|PERFORMANCE|AVAILABILITY];
```

`DB_FILE_NAME_CONVERT` parameter -  used when you are using different directory structure in standby database compare to primary database data files location.


Oracle Data Guard Services
* Redo Transport Services
  * Transmit redo data from the primary system to the standby systems in the configuration 
  * Manage the process of resolving any gaps in the archived redo log files due to a network failure 
  * Automatically detect missing or corrupted archived redo log files on a standby system and automatically retrieve replacement archived redo log files from the primary database or another standby database.
* Apply Services - automatically apply the redo data on the standby database to maintain consistency with the primary database.
  * For physical standby databases, applies redo data on the standby database using standard recovery techniques of an Oracle database.
  * For logical standby databases,first transforms the received redo data into SQL statements and then executes the generated SQL statements on the logical standby database.
* Role Transitions - change the role of a database using either a switchover or a failover operation. An Oracle database operates in one of two roles: primary or stand by. A switchover is a role reversal between the primary database and one of its standby databases.



(DGMGRL) to:
* Create and enable Oracle Data Guard configurations, including setting up redo transport services and apply services 
* Manage an entire Oracle Data Guard configuration from any system in the configuration 
* Manage and monitor Oracle Data Guard configurations that contain Oracle RAC primary or standby databases * * Simplify switchovers and failovers by allowing you to invoke them using either a single key click in Oracle Enterprise Manager Cloud Control or a single command in the DGMGRL command-line interface.
* Enable Oracle Data Guard fast-start failover to fail over automatically when the primary database becomes unavailable. When fast-start failover is enabled, the Oracle Data Guard broker determines if a failover is necessary and initiates the failover to the specified target standby database automatically,

`dgmgrl` (Data Guard Manager Command Line Interface) to narzędzie dostarczane przez Oracle, umożliwiające zarządzanie konfiguracjami Oracle Data Guard w sposób zcentralizowany i ustandaryzowany. Poniżej przedstawiamy szczegółowy opis funkcjonalności, zastosowań oraz wymagań tego narzędzia.

dgmgrl (Data Guard Manager Command Line Interface) to główne narzędzie używane do:
* Konfiguracji i zarządzania Data Guard Brokerem: Umożliwia tworzenie, modyfikację i monitorowanie konfiguracji Data Guard.
* Monitorowania stanu konfiguracji: Pozwala sprawdzać, czy wszystkie bazy danych w konfiguracji działają prawidłowo oraz są poprawnie synchronizowane.
* Przeprowadzania operacji administracyjnych: Narzędzie umożliwia wykonywanie operacji przełączeń (switchover), awaryjnego przełączenia (failover) czy weryfikacji integralności konfiguracji.

dgmgrl upraszcza proces zarządzania rozproszonymi środowiskami, gdzie kilka baz danych musi współpracować w ramach jednej konfiguracji Data Guard.

Łączenie się z konfiguracją:
```
dgmgrl sys/hasło@nazwa_aliasu_bazy

DGMGRL> SHOW CONFIGURATION;   
DGMGRL> SHOW DATABASE 'nazwa_bazy';           # szczegoly konfiguracji danej bazy




DGMGRL> SWITCHOVER TO 'nazwa_bazy_zapasowej'; # przelaczenie na baze zapasowa
DGMGRL> VALIDATE DATABASE 'nazwa_bazy';       #  weryfikacji konfiguracji

```

Aby móc korzystać z dgmgrl, należy spełnić następujące wymagania:
* Oracle Enterprise Edition: Data Guard jest funkcjonalnością dostępną głównie w wersji Enterprise.
* Skonfigurowany Data Guard Broker: Przed użyciem dgmgrl, system musi mieć poprawnie skonfigurowaną infrastrukturę Data Guard Broker, w tym odpowiednią konfigurację bazy głównej i zapasowych baz danych.
* Odpowiednie uprawnienia: Użytkownik łączący się do konfiguracji powinien posiadać odpowiednie uprawnienia (np. SYSDBA), aby móc wykonywać operacje administracyjne.


### Oracle Data Guard Startup & Shutdown Steps
#### Data Guard Shutdown Sequence
* Stop log apply service or MRP and shutdown the standby
```
SQL> ALTER DATABASE RECOVER MANAGED STANDBY DATABASE CANCEL;
SQL> SHUT IMMEDIATE;
```
* Stop log shipping from primary and shutdown primary database
```
SQL> ALTER SYSTEM SET log_archive_dest_state_2='DEFER';
SQL> SHUT IMMEDIATE;
```

#### Data Guard Startup Sequence
* Startup primary database and enable log shipping
```
SQL> STARTUP;
SQL> ALTER SYSTEM SET log_archive_dest_state_2='ENABLE';
```
* Startup standby and enable log apply service or MRP
```
SQL> startup nomount;
SQL> alter database mount standby database;

SQL> ALTER DATABASE RECOVER MANAGED STANDBY DATABASE DISCONNECT FROM SESSION;
```