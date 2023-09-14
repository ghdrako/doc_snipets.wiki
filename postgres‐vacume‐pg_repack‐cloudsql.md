* https://cloud.google.com/sql/docs/postgres/extensions#pg_repack
* https://reorg.github.io/pg_repack/

```
psql -U postgres -d testdb;  # connect as cloudsqlsuperuser typical postgres
GRANT testuser TO postgres;
CREATE EXTENSION pg_repack;
```
```
$> pg_repack -h <hostname> -d testdb -U csuper1 -k -t t1
```
```
REVOKE testuser FROM csuper1;
```