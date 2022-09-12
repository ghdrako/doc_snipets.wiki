### psql

* Tips https://psql-tips.org/psql_tips_all.html
```
psql -d mydb -U myuser              - connect to postgresql on local host
psql -h myhost -d mydb -U myuser    - connect to postgresql on remote host
psql "sslmode=verify-ca sslrootcert=server-ca.pem \
      sslcert=client-cert.pem sslkey=client-key.pem \
      hostaddr=01.23.45.67 \
      user=postgres dbname=postgres"
```

#### Execute scripy as single transaction
```
psql -1 -f myscript.sql
psql --single-transaction -f myscript.sql
```
or in script:
```
BEGIN
...
COMMIT
```
### Execute script to exit in first error
The default mode for the psql script tool is to continue processing when it finds an error.
```
psql -f test.sql -v ON_ERROR_STOP=on
```
or in initial line of script:
```
\set ON_ERROR_STOP on
```