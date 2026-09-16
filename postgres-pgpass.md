---
tags:
  - database
  - postgres
---

# Postgres pgpass

* https://www.postgresql.org/docs/current/libpq-pgpass.html

#### .pgpass
```
hostname:port:database:username:password
echo  "*:*:*:replication_user: $REP_USER_PASSWORD "  >> .pgpass
chmod 0600 ./.pgpass
export PGPASSFILE='/home/user/.pgpass'
```