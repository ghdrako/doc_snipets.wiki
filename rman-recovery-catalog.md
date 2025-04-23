* https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/managing-recovery-catalog.html

* https://support.oracle.com/epmos/faces/DocumentDisplay?_afrLoop=169951559930843&parent=EXTERNAL_SEARCH&sourceId=FAQ&id=1362501.1&_afrWindowMode=0&_adf.ctrl-state=slvw1tnpi_4


select * from rcver;

upgrade catalog;

During the upgrade itself, no targets should be performing a backup to the catalog. Otherwise you may encounter issues caouse need to restore catalog from backup and perform upgrade once again.


