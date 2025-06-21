* https://www.postgresql.org/docs/current/pgupgrade.html
* https://www.crunchydata.com/blog/examining-postgres-upgrades-with-pg_upgrade

#### Minor upgrade
1. Backup
```
pg_basebackup -D /backup/base_bkp_b4_minor_upg -F tar fetch
```
2. Stop server
```
select version();

pg_ctl stop
```
3. Install binaries
```
yum list postgresql15-server*
sudo yum install postgresql15-15.7-1PDGD.rhe17*
```
4. Start server
```
pg_ctl starty
```
5. Verification
```
psql --version

select version();
```


### Major upgrade


#### Weryfikacja prerequisits
1. Nie ma prepared tranactions

#### Upgrade

Upgrade method
* Link (Use hard link to references data files ${PGDATA})
* Copy ( Copies data ${PGDATA} from old cluster to new cluster)

![obraz](https://github.com/user-attachments/assets/80142632-8ccf-4987-a3a5-36413bf2800d)


1. Create backup
2. Install new binaries
3. pg upgrade check
4. stop db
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