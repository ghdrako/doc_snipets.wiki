* https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/managing-recovery-catalog.html

* https://support.oracle.com/epmos/faces/DocumentDisplay?_afrLoop=169951559930843&parent=EXTERNAL_SEARCH&sourceId=FAQ&id=1362501.1&_afrWindowMode=0&_adf.ctrl-state=slvw1tnpi_4


select * from rcver;

upgrade catalog;

During the upgrade itself, no targets should be performing a backup to the catalog. Otherwise you may encounter issues caouse need to restore catalog from backup and perform upgrade once again.

You must use a recovery catalog to manage RMAN metadata for all physical databases, both primary and standby databases, in the Data Guard environment. RMAN uses the recovery catalog as the single source of truth for the Data Guard environment.

#### Register database
RMAN registers the physical standby database and also performs a full resynchronization using the standby control file.
```
RMAN> CONNECT TARGET sbu@dgprod2
RMAN> CONNECT CATALOG rco@catdb
RMAN> REGISTER DATABASE;
```
```
% rman TARGET / CATALOG rco@catdb;
STARTUP MOUNT;
REGISTER DATABASE; # database must be Mount or open
REPORT SCHEMA; # verify registration
```

#### Virtual Private Catalogs
By default, all of the users of an RMAN recovery catalog have full privileges to read, select, insert, update, and delete any metadata in the catalog. 

Each virtual private catalog is owned by a database schema user which is different than the user who owns the recovery catalog.



