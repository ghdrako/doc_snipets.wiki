You can find configuration settings for roles and databases in the catalog table [pg_db_role_setting](https://www.postgresql.org/docs/current/catalog-pg-db-role-setting.html).
```
SELECT r.rolname, d.datname, rs.setconfig
FROM   pg_db_role_setting rs
LEFT   JOIN pg_roles      r ON r.oid = rs.setrole
LEFT   JOIN pg_database   d ON d.oid = rs.setdatabase
WHERE  r.rolname = 'myrole' OR d.datname = 'mydb';
```
The next lower instance determines the default state of the search_path, which is postgresql.conf in this case or command-line options at server start

To **unset** any settings of a role or database - the search_path in this particular example:
```
ALTER ROLE myrole RESET search_path;
```
Or:
```
ALTER DATABASE mydb RESET search_path;
```
Or:
```
ALTER ROLE myrole in DATABASE mydb RESET search_path;
```

Essentially, the RESET command deletes a row from ``pg_db_role_setting``