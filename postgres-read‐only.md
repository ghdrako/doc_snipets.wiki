```
SET default_transaction_read_only TO off;
ALTER USER [username] SET default_transaction_only TO off;
ALTER DATABASE [dbname] SET default_transaction_only TO off;
ALTER SYSTEM SET default_transaction_read_only TO off;  -- This will add or update the setting in data/postgresql/postgresql.auto.conf
SELECT * from pg_settings WHERE name = 'default_transaction_read_only';
```

PostgreSQL has a configuration parameter call [default_transaction_read_only](https://www.postgresql.org/docs/current/runtime-config-client.html#GUC-DEFAULT-TRANSACTION-READ-ONLY). Setting default_transaction_read_only globally to on forces all connections to disallow writes to the database. default_transaction_read_only is a reloadable parameter, so you do not need to restart your Postgres instance to use it.
```
ALTER SYSTEM SET default_transaction_read_only TO on;
SELECT pg_reload_conf();
SHOW default_transaction_read_only;

postgres=# INSERT INTO abc VALUES (2) RETURNING id;
ERROR:  cannot execute INSERT in a read-only transaction
```

### Cavits default_transaction_read_only
* default_transaction_read_only can be overriden in a session, even if the value is set database-wide
```
postgres=# SHOW default_transaction_read_only ;
 default_transaction_read_only
-------------------------------
 on
(1 row)

postgres=# SET default_transaction_read_only TO off;
SET

postgres=# INSERT INTO abc VALUES (2) RETURNING id;

 id
----
  2
(1 row)

INSERT 0 1
```
* when utilizing `default_transaction_read_only` with an application, you must also ensure your app can be configured to send only read queries to the database, ensuring a smooth user experience.