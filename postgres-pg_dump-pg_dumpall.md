---
tags:
  - backup
  - database
  - disaster-recovery
  - postgres
---

# Postgres pg dump pg dumpall

#### Monitoring progres pv
* https://gist.github.com/kmatt/2783910

Script to automatem backup
* https://wiki.postgresql.org/wiki/Automated_Backup_on_Linux.

### pg_dumpall

pg_dumpall backs up all databases in a PostgreSQL cluster, including global objects like roles and tablespaces.

The output of pg_dumpall is a plain-text script containing SQL commands that can be fed into [psql](https://www.postgresql.org/docs/current/app-psql.html) to recreate all the databases and their contents. Under the hood, pg_dumpall achieves this by internally calling pg_dump for each individual database in the cluster.


```
pg_dumpall -U admin --data-only -f all_databases_data.sql
pg_dumpall -U admin --schema-only -f all_databases_schema.sql
```



The key difference between pg_dump and pg_dumpall is that pg_dumpall includes cluster-level objects like user roles and permissions while pg_dump focuses on a single database. 



#### g, -globals-only: Dump only global objects (roles and tablespaces), no databases
Generally need to run `pg_dump` on each database individually, plus `pg_dumpall -g` to save all of your globals, plus back up any configuration files like pg_hba.conf or postgresql.conf that aren't saved by either pg_dump or by pg_dumpall.

Users live at the instance level. If you create a normal database dump, you will get all of the permissions, but you won’t get all of the CREATE 
USER statements. globals are not included in a normal dump—they will only be extracted by pg_dumpall.

 It does not support a custom or directory format and therefore does not offer multi-core support. So we only want to dump globals but database data using custom or directory format - is mach effective 

 If we only want globals, we can run pg_dumpall using the -g option:  `pg_dumpall -g > /tmp/globals.sql`

```
 #!/bin/sh
 BACKUP_DIR=/tmp/
 pg_dumpall -g > $BACKUP_DIR/globals.sql
 for x in $(psql -c "SELECT datname FROM  pg_database
 WHERE  datname NOT IN ('postgres', 'template0', 'template1')" 
postgres -A -t)
 do
 pg_dump -Fc $x > $BACKUP_DIR/$x.fc done
```
 It will first dump globals and then loop through the list of databases to extract them one by one in a custom format.

### pg_dump
* global objects such as roles and tablespaces are **excluded** from the dump

`pg_dump` connects to the database and opens a large, **repeatable read transaction** that simply reads all of the data committed before the start of the transaction. Remember, a repeatable read ensures that PostgreSQL creates a consistent snapshot of the data, which does not change throughout  the transactions. In other words, a dump is always consistent—no foreign keys will be violated. The output is a snapshot of data as it was when the dump started. Consistency is a key factor here. It also implies that changes made to the data when the dump is running won’t make it to the backup anymore.

A dump simply reads everything—therefore, there are no separate permissions to be able to dump something. As long as you can read it, you can back it up.

There is no way to pass a password to pg_dump. You can enforce a password prompt, but you cannot pass the parameter to pg_dump using a command-line option. T he reason for this is simply because the password might show up in the process table and be visible to 
other people.

Way to provide password to pg_dump:
 * Using environment variables
 * Using .pgpass to pass connection information
 * Using service files


```
pg_dump -Fc | gzip -9 -c > dumpfile.gz
```

* [pg_dump](https://www.postgresql.org/docs/current/app-pgdump.html)

Dump only selected schemas 
```
pg_dump -U admin -d company -n 'p*' -f company_backup.sql
pg_dump -U admin -d company -n 'schema1' -n 'schema2' -f company_backup.sql
```
Exclude Specific Tables -T
```
pg_dump -U admin -d company -T logs -f company_backup.sql
```
Select tables
```
pg_dump -U admin -d company -t '*order*' -f company_backup.sql
```
Keep in mind that `-n` and `-N` flags have no effect when specifying a `-t` option.

Dump remote database using SSH tunnel
```
ssh user@remote_host "pg_dump -U admin -d company" > company_backup.sql
```




Creating logical backups of your PostgreSQL database

##### Cavits
Backing up large databases with pg_dump can be very slow, and restoring them can be very slow, too. Because pg_dump holds an MVCC snapshot while it's running, the lengthy backup can be a problem not only in terms of resource utilization, but also because it could result in database bloat that you subsequently need to clean up with VACUUM or, if things get real bad, [maybe even with VACUUM FULL](https://rhaas.blogspot.com/2014/03/vacuum-full-doesnt-mean-vacuum-but.html).

if you use pg_dump to dump a database and later try to restore that dump on a newer version of the database, you may get errors. If you take the dump using the version of pg_dump that matches the server version where you intend to restore, this problem shouldn't happen, but if you try to restore an existing, older dump on a new version, it can, and sometimes I ended up doing that, and having to manually adjust the dump to get it to restore.


### Extracting subsets of data
* `-a`: This only dumps the data and does not dump the data structure
* `-s`: This dumps the data structure but skips the data
* `-n`: This only dumps a certain schema
* `-N`: This dumps everything but excludes certain schemas
* `-t`: This only dumps certain tables
* `-T`: This dumps everything but certain tables (this makes sense if you want to exclude logging tables and so on



``-t`` - what table include
```
pg_dump -f users.sql -t forum.users -t forum.user_pk_seq forumdb
```
``-T`` - what table exclude
```
pg_dump -f users.sql -T forum.users -T forum.user_pk_seq forumdb
```
```
pg_dump -f posts.sql -t forum.posts -a -v forumdb
```
####  dump only the database schema without any data in it
```
pg_dump -s -f database_structure.sql forumdb
```

#### dump the database content without any DDL statement
```
pg_dump -a -f database_content.sql forumdb
```

If you migrate the content of the database to another engine, such as another relational database,
you should use options such as ``--inserts`` or ``--column-inserts`` to make the database backup
more portable.

#### Compression
pg_dump provides a special command-line option, -Z, which accepts an integer from 0 to 9 to
indicate a compression level for the backup to produce. The level 0 means no compression at all,
while 9 is the highest compression available.
```
pg_dump -f backup_forumdb_compressed.sql.gz -Z 9 forumdb
```
Compression can be applied to plain text (i.e., SQL) dumps, and to directory format, but not to
the tar output format.

#### Dump formats

All formats except plain SQL must be used with pg_restore for restoration and, therefore, are not suitable for manual editing.

Backup formats are specified by the -F command-line argument to pg_dump, which allows for one of the following values:
* **c (custom)** is the PostgreSQL-specific format within a single file archive.
* **d (directory)** is a PostgreSQL-specific format that’s compressed, where every object is split across different files within a directory.
* **t (tar)** is a .tar uncompressed format that, once extracted, results in the same layout as the one provided by the directory format

```
pg_dump -Fc --create -f backup_forumdb.backup forumdb
```
The produced output file is smaller in size than the plain SQL one and can’t be edited as text because it is binary. 



To dump a database called mydb into a SQL-script file:
```
pg_dump mydb > “/opt/mydb_dump.sql”
```
To reload such a script into a (freshly created) database named newdb:
```
psql -d newdb -f “/opt/mydb_dump.sql”
```
To dump a database into a custom-format archive file:
```
pg_dump -Fc mydb > “/opt/mydb_dump.dump”

```
To reload an archive file into a (freshly created) database named newdb:
```
pg_restore -d newdb “/opt/mydb_dump.dump”
```
To dump a single table named mytab
```
pg_dump -t mytab mydb > “/opt/mydb_dump.sql”
pg_dump -U postgres -Fc -t sales mydb > sales.dump
pg_restore -U postgres -t sales -d newdb sales.dump
```
To dump the database with the log file using user test
```
pg_dump -U test -v -f “/opt/mydb_dump.sql” mydb 2>>“/opt/mydb_log.log”
```
To dump only structure without data
```
pg_dump -sU test -v -f “/opt/mydb_dump.sql” mydb 2>>“/opt/mydb_log.log”
```

To take insert scripts of particular table
```
pg_dump --column-inserts -a -t mytab -U test mydb > “/opt/mytab_inserts.sql”
```
To dump only specific tables with data
```
pg_dump -U test -n schema1 -t BCL_* -f “/opt/BCL_TABLES.sql” mydb
```


```
# dump all tables whose names start with emp in the ebk schema, except for the table named employee_log:
$ pg_dump  <db> -U <user> -t 'ebk.emp*' -T <schema>.employee_log  > db.sql


#To dump all schemas whose names start with east or west and end in gsm, excluding any schemas whose names contain the word test:
$ pg_dump -n 'east*gsm' -n 'west*gsm' -N '*test*' mydb > db.sql


# The same, using regular expression notation to consolidate the switches:
$ pg_dump -n '(east|west)*gsm' -N '*test*' mydb > db.sql

# To dump all database objects except for tables whose names begin with ts_:
$ pg_dump -T 'ts_*' mydb > db.sql

# To specify an upper-case or mixed-case name in -t and related switches, you need to double-quote the name; else it will be folded to lower case  # But double quotes are special to the shell, so in turn they must be quoted. 
$ pg_dump -t "\"MixedCaseName\"" mydb > mytab.sql


# To dump a database into a custom-format archive file:
$ pg_dump -Fc mydb > db.dump

# To dump a database into a directory-format archive:
$ pg_dump -Fd mydb -f dumpdir
```


#### Dump in parallel - performance - only directory-format
```
# To dump a database into a directory-format archive in parallel with 5 worker jobs:
$ pg_dump -Fd mydb -j 5 -f dumpdi

```

#### Extract ddl
```
pg_dump -U <user_name> -h <host> <database> -s -t <table_or_view_names> -f <table_or_view_names>.sql
pg_dump -t 'schema-name.table-name' --schema-only database-name
pg_dump -d appdb -s -t city -t street  # generate ddl table city and street
pg_dump -d appdb -s                    # generate ddl all objects in appdb database


```

#### Send ddl to oter instances
Po utworzenu tabeli i pk na instancji pub mozna latwo taka sama strukture odtworzyc na instancji sub - ekstrakcja ddl i wykonanie na sub
```
pg_dump -t table1 -s pub -p 5433 --schema-only | psql  -p 5434 sub
```

#### Pg_dump dla replikacji logicznej inicjacjalne utworzenie schematu

pg_dump \
  -h localhost \
  -U postgres \
  -d moja_baza \
  --schema=public \
  --table=public.tabela1 \
  --table=public.tabela2 \
  --schema-only \
  --no-owner \
  --no-privileges \
  --no-tablespaces \
  --exclude-table-data='*' \
  --section=pre-data \
  -f schema_init.sql


--section=pre-data

W PostgreSQL sekcje dumpa to:

* pre-data → CREATE TABLE (bez indeksów, bez FK)
* data → INSERT-yq
* post-data → indeksy, constrainty, FK, trigger

Czyli --section=pre-data = tylko definicje tabel

Czasem nawet w pre-data pojawią się constrainty typu CHECK.
Wtedy możesz zrobić
pg_dump \
  -h localhost \
  -U postgres \
  -d moja_baza \
  --table=public.tabela1 \
  --table=public.tabela2 \
  --schema-only \
  --section=pre-data \
  --no-owner \
  --no-privileges \
  | sed '/CONSTRAINT/d' \
  > schema_init.sql


pg_dump \
  -U postgres \
  -d moja_baza \
  --table=public.tabela1 \
  --table=public.tabela2 \
  --schema-only \
  --section=pre-data \
  --no-owner \
  --no-privileges \
  --no-comments \
  -f 00_schema_init.sql



--section=sectionname

    Only dump the named section. The section name can be pre-data, data, or post-data. This option can be specified more than once to select multiple sections. The default is to dump all sections.

 * The data section contains actual table data, large-object contents, sequence values, and statistics for tables, materialized views, and foreign tables.
* Post-data items include definitions of indexes, triggers, rules, statistics for indexes, and constraints other than validated check and not-null constraints. 
* Pre-data items include all other data definition items.


Jest jeszcze --schema-only trochę inaczej działka niż pre-data

-s
--schema-only

    Dump only the object definitions (schema), not data or statistics.

    This option cannot be used with --data-only or --statistics-only. It is similar to, but for historical reasons not identical to, specifying --section=pre-data --section=post-data.

    (Do not confuse this with the --schema option, which uses the word “schema” in a different meaning.)

    To exclude table data for only a subset of tables in the database, see --exclude-table-data.
