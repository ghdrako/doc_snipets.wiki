* https://oracle-base.com/articles/19c/data-guard-setup-using-broker-19c
* https://github.com/Huachao/azure-content/blob/master/articles/virtual-machines/virtual-machines-configuring-oracle-data-guard.md
* https://www.ahmedbaraka.com/a024-oracle-database-19c-primary-and-physical-standby-databases/
* https://docs.oracle.com/en/cloud/paas/base-database/dg-dbcli/#articletitle

Installation
* Creating a Physical Standby Task 1: Create a Backup Copy of the Primary Database Data Files
* Creating a Physical Standby Task 2: Create a Control File for the Standby Database
  * Create the control file for the standby database (the primary database does not have to be open, but it must at least be mounted).
```
SQL> ALTER DATABASE CREATE STANDBY CONTROLFILE AS '/tmp/boston.ctl'; -- on primary
```
The ALTER DATABASE command designates the database that is to operate in the standby role; in this case, a database named boston.
You cannot use a single control file for both the primary and standby databases. They must each have their own file.
* Creating a Physical Standby Task 3: Create a Parameter File for the Standby Database
```
SQL> CREATE PFILE='/tmp/initboston.ora' FROM SPFILE;
```
Create a server parameter file from this parameter file, after it has been modified to contain parameter values appropriate for use at the physical standby database.