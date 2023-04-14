* [System Administration Functions](https://www.postgresql.org/docs/current/functions-admin.html)

```
pg_reload_conf ()
pg_cancel_backend ( pid integer ) 
pg_terminate_backend ( pid integer, timeout bigint DEFAULT 0 )
```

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
```
\l
DROP DATABASE <dbname> WITH (FORCE);
```