PostgreSQL extension repositories available ([PGXN](https://pgxn.org/), [dbdev](https://database.dev/), [Trunk](https://pgt.dev/)), and [pgxman](https://pgxman.com/).

* [Extension list](https://gist.github.com/joelonsql/e5aa27f8cc9bd22b8999b7de8aee9d47)
* [Framwork to build extension](https://gist.github.com/joelonsql/e5aa27f8cc9bd22b8999b7de8aee9d47)
* https://www.postgresql.org/download/products/6-postgresql-extensions/
* https://wiki.postgresql.org/wiki/PL_Matrix

### pg_vector
https://jkatz05.com/post/postgres/pgvector-overview-0.5.0/

### pg_analitics
* https://github.com/paradedb/paradedb/tree/dev/pg_analytics

* https://github.com/cpursley/walex

### pg_crash Chaos Monkey
* https://github.com/cybertec-postgresql/pg_crash
### https://github.com/hapostgres/pg_auto_failover

#### pgsql http - HTTP client for PostgreSQL, retrieve a web page from inside the database. 
* https://github.com/pramsey/pgsql-http/

#### pginspect - low-level inspection of database pages 
* https://www.postgresql.org/docs/current/pageinspect.html
#### pgbuffercache
* https://www.postgresql.org/docs/current/pgbuffercache.html
* auth_delay extension - causes the server to pause briefly before reporting authentication failure, to make brute-force attacks on database passwords more difficult.
  * https://www.postgresql.org/docs/current/auth-delay.html

#### pgstattuple — obtain tuple-level statistics
* https://www.postgresql.org/docs/current/pgstattuple.html

#### pg_failover_slots
* https://github.com/EnterpriseDB/pg_failover_slots

#### pg_checksum
* https://www.postgresql.org/docs/current/app-pgchecksums.html
* https://www.cybertec-postgresql.com/en/postgresql-creating-checksums-for-tables/

Data checksums are a mechanism to ensure the integrity of data stored in PostgreSQL. When enabled, PostgreSQL calculates and stores checksums for each block of data in the database. During reads, the checksums are recalculated, and any discrepancy indicates possible data corruption. This helps in early detection of issues, providing a higher level of data reliability. Enabling data checksums is especially valuable in critical production environments where data integrity is paramount, offering an additional layer of protection against silent data corruption.
* verify if is instaled
```
systemctl stop postgresql-15      
pg_checksums --check -D /path/to/data_directory
systemctl start postgresql-15
```
Or
```
SHOW data_checksums;
```
* Enable data checksums
```
systemctl stop postgresql-15 
pg_checksums --enable -D /var/lib/pgsql/15/data/  
systemctl start postgresql-15
```
* Once checksums are enabled, subsequent calls to ``pg_checksums --check`` can successfully verify the integrity of data pages.

