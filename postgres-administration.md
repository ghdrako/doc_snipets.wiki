---
tags:
  - database
  - postgres
---

# Postgres administration

* [System Administration Functions](https://www.postgresql.org/docs/current/functions-admin.html)
* https://momjian.us/main/writings/pgsql/administration.pdf


#### Stop instance
```
pg_reload_conf ()
pg_cancel_backend ( pid integer ) 
pg_terminate_backend ( pid integer, timeout bigint DEFAULT 0 )  -- safer then kill -9 pid
```

#### Inicializing postgres second cluster
```
initdb --pgdata /var/lib/pgsql/15/data2 
```
Modify port in postgresql.conf because 5432 is lock by first cluster
```
pgctl start -D /var/lib/pgsql/15/data2 
```
#### Verify that postgres is running
```
ps -ef |grep postgres # verify ranong postmaster proces
ipcs -a   # verify postgres shared memory segment

```
#### Drop process
``SELECT pg_cancel_backend(<process_id>);``
#### Remove long running queries
PostgreSQL offers two functions to kill slow queries:
* pg_cancel_backend: Terminate the query and keep the connection alive
* pg_terminate_backend: Terminate the database connection including the query
```
SELECT pg_sleep(1000000);  -- simulate long running query
SELECT * 
FROM pg_stat_activity 
WHERE datname IS NOT NULL
  AND state = 'active'
ORDER BY query_start 
LIMIT 1;
SELECT pg_cancel_backend(1207);
SELECT pg_terminate_backend(1207);

```
#### Enable Archive Log mode
![obraz](https://github.com/user-attachments/assets/82641f3f-2084-4c5e-8a8a-cfb29bc077ee)
Parameters like wall_keep_segments and wall_keep_size influence how long Postgres retains wall segments locally before recycling them.By enabling archiving, we will basically be copying the wall log files from the PG underscore wall to a separate location.There are three parameters to change to enable archiving.
* archive_mode
* archive_command
* wal_level


#### manage users
Change a role's password:
```
ALTER ROLE davide WITH PASSWORD 'hu8jmn3';
```
Change a password expiration date, specifying that the password should expire at midday on 4th May 2015 using the time zone which is one hour ahead of UTC:
```
ALTER ROLE chris VALID UNTIL 'May 4 12:00:00 2015 +1';
```

Make a password valid forever:
```
ALTER ROLE fred VALID UNTIL 'infinity';
```

Ustawienie wymuszenia zmiany hasla
```
ALTER ROLE n1402431 VALID UNTIL '2024-12-04 12:00:00+00';
```


#### drop database
Do not use the database you want to drop.
```
psql -h localhost postgres postgres
```
1. Make sure no one can connect to this database. You can use one of following methods (the second seems safer, but does not prevent connections from superusers).

```
\l

/* Method 1: update system catalog */
UPDATE pg_database SET datallowconn = 'false' WHERE datname = 'mydb';

/* Method 2: use ALTER DATABASE. Superusers still can connect!*/
select datconnlimit from pg_database where datname='mydb';
ALTER DATABASE mydb CONNECTION LIMIT 0; 
...
-- restore limit ( -1 unlimited)
ALTER DATABASE mydb CONNECTION LIMIT x; 



ALTER ROLE x SET CONNECTION LIMIT 0;



```
2. Force disconnection of all clients connected to this database, using [pg_terminate_backend](https://www.postgresql.org/docs/current/functions-admin.html#FUNCTIONS-ADMIN-SIGNAL-TABLE).
```
     SELECT pg_terminate_backend(pid)
     FROM pg_stat_activity
     WHERE datname = 'mydb';

     /* For old versions of PostgreSQL (up to 9.1), change pid to procpid:

     SELECT pg_terminate_backend(procpid)
     FROM pg_stat_activity
     WHERE datname = 'mydb'; */
```

3. Drop the database.
```
     DROP DATABASE mydb;
```
Step 1 requires superuser privileges for the 1st method, and database owner privileges for the 2nd one. Step 2 requires superuser privileges. Step 3 requires database owner privilege.


Postgres 13 adds the FORCE option for DROP DATABASE. See [filiprem's answer](https://dba.stackexchange.com/a/11895/3684).
* https://www.postgresql.org/docs/13/sql-dropdatabase.html

The shell utility [dropdb](https://www.postgresql.org/docs/current/app-dropdb.html) is basically just a wrapper around the SQL command and inherits the same option. So it's simple and reliable from the shell now, too:
```
dropdb mydb --force
```
Or short:
```
dropdb mydb -f
```

```
DROP DATABASE <dbname> WITH (FORCE);
```

### Read only database mode
