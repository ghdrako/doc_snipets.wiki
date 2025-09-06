* https://www.postgresql.org/docs/current/pgupgrade.html
* https://www.crunchydata.com/blog/examining-postgres-upgrades-with-pg_upgrade

#### Minor upgrade
1. Backup
```
pg_basebackup -D /backup/base_bkp_b4_minor_upg -F tar fetch
```
Polecany backup fizyczny calego klastra. 

Backup logiczny jest wolniejszy i tylko pojedyncze bazy ewentualnie pg_dump_al;
```
mkdir upgrade_backup
cd upgrade_backup
pwd
pg_dump -U postgres -d <debname> -F -c -f <dbname>_buckup.dump 
```

2. Stop server
```
select version();

pg_ctl stop
```
or
```
sudo systemctl status postgres
sudo systemctl stop postgres
sudo systemctl status postgres
```

3. Install binaries
```
yum list postgresql15-server*
sudo yum install postgresql15-15.7-1PDGD.rhe17*
```
or
```
sudo apt-get update
sudo apt-get install postgresql-15
```
4. Start server
```
pg_ctl starty
```
```
sudo systemctl start postgres
sudo systemctl status postgres
```
5. Verification
```
psql --version

select version();
```
```
psql -U postgres -c "select version();"
```

Post upgrade task to update statistics
```
ANALYZE VERBOSE;
```



### Major upgrade
For the pg_upgrade utility to work effectively in upgrading the major version to another, the following needs to be done.
* Prepare the environment by stopping the old server (current version server), installing the new server, and making sure that the old cluster is compatible with the new one.
* `pg_upgrade` utility copies the old cluster’s data to the new cluster’s data directory. It also copies the old bin directory to the new cluster. Once the
checks and upgrade are completed successfully, we will need to analyze and optimize the new cluster by running the vacuumdb command provided at the end of the upgrade process. We also need to perform necessary testing of the application to ensure everything with the new version works as expected.





#### Weryfikacja prerequisits
1. Nie ma prepared tranactions

#### Upgrade

Upgrade method
* Link (Use hard link to references data files ${PGDATA})
* Copy ( Copies data ${PGDATA} from old cluster to new cluster)

![obraz](https://github.com/user-attachments/assets/80142632-8ccf-4987-a3a5-36413bf2800d)

0. Check current verion
1. Create backup
2. Install new binaries
```
sudo apt-get update
sudo apt-get install postgresql-16 postgresql-server-dev-16 -y
```
3. stop db
```
sudo systemctl status postgresql.service
sudo systemctl stop postgresql.service
sudo systemctl status postgresql.service
```
4. pg upgrade check
```
/usr/lib/postgresql/16/bin/pg_upgrade \
--old-datadir=/var/lib/postgresql/13/main \
--new-datadir=/var/lib/postgresql/16/main \
--old-bindir=/usr/lib/postgresql/13/bin \
--new-bindir=/usr/lib/postgresql/16/bin \
--old-options '-c config_file=/etc/postgresql/13/main/
postgresql.conf' \
--new-options '-c config_file=/etc/postgresql/16/main/
postgresql.conf' \
--check
```
  * `/usr/lib/postgresql/16/bin/pg_upgrade` : This is the path to the pg_upgrade executable from PostgreSQL 16. The tool is responsible for performing the upgrade from one major version of PostgreSQL to another.
  * `--old-datadir=/var/lib/postgresql/13/main` : Shows the data directory of the old PostgreSQL version (13). This directory contains the database files for PostgreSQL 13.
  * `--new-datadir=/var/lib/postgresql/16/main` : Shows the data directory where the new PostgreSQL version (16) will store its database files.
  * `--old-bindir=/usr/lib/postgresql/13/bin` : Shows the binary directory of the old PostgreSQL version (13). This is where the executables (such as postgres , pg_ctl , and so on) for PostgreSQL13 are located.
  * `--new-bindir=/usr/lib/postgresql/16/bin` : Specifies the binary directory of the new PostgreSQL version (16). This directory contains the executables for PostgreSQL 16.
  * `--old-options '-c config_file=/etc/postgresql/13/main/postgresql.conf '` : This shows the configuration file to be used by the old server during the upgrade process.
  * `--new-options '-c config_file=/etc/postgresql/16/main/postgresql.conf '` : This shows the configuration file for the new server during the upgrade process.
  * `--check` : This flag tells pg_upgrade to perform a " dry run " of the upgrade. It checks for potential issues that might prevent the upgrade from being successful but does not actually perform the upgrade. This is an important step to identify any incompatibilities or problems before proceeding with the actual upgrade.
5. pg_upgrade
6. start db
7. post upgrade steps
8. delete old binaries









```
pg_upgrade --clone
```
```
pg_upgrade --link  # -k use hardlink to migration
```
instead of copying files to the new cluster NOTE: remove this option if you need to keep a local copy of the old cluster's data files. This will increase the time it takes the upgrade to run as well as the size of the cluster on disk. You can NOT go back after using ``-k``. 



Reflinks are like a snapshot of a file. The old cluster will be preseved and the new cluster have only a point to old data plus the changed data incrementaly. If you need to start old cluster again,no problem. To use, you need a filesystem that supports reflinks and use pg_upgrade –clone instead –link.


* ``pg_upgrade with –link`` option, that use *hardlinks*.
* ``pg_upgrade with –clone`` option uses *reflinks*, that are a different approach but requires that filesystem have reflinks enabled (``mkfs.xfs -m reflink=1``)

```
time /usr/pgsql-12/bin/pg_upgrade --old-bindir /usr/pgsql-11/bin --new-bindir /usr/pgsql-12/bin --old-datadir /var/lib/pgsql/11/data --new-datadir /var/lib/pgsql/12/data --link --check
```
You can use pg_upgrade --check to perform only the checks, even if the old server is still running. 


Upgrade:
```
time /usr/pgsql-12/bin/pg_upgrade --old-bindir /usr/pgsql-11/bin --new-bindir /usr/pgsql-12/bin --old-datadir /var/lib/pgsql/11/data --new-datadir /var/lib/pgsql/12/data --link
```