https://postgresql-anonymizer.readthedocs.io/en/stable/
#### Install as extension in instance
```
ALTER DATABASE foo SET session_preload_libraries = 'anon';
CREATE EXTENSION anon CASCADE;
SELECT anon.init();
```
#### Install as docker
```
docker pull registry.gitlab.com/dalibo/postgresql_anonymizer:stable
docker run -d -e POSTGRES_PASSWORD=x -p 6543:5432 registry.gitlab.com/dalibo/postgresql_anonymizer
export PGPASSWORD=x
psql --host=localhost --port=6543 --user=postgres
# SELECT anon.partial_email('daamien@gmail.com');
     partial_email
-----------------------
 da******@gm******.com
(1 row)
```

#### Install in CloudSQL for Postgres 
* https://cloud.google.com/sql/docs/postgres/extensions#postgresql_anonymizer
```
cloudsql.enable_anon flag to on
```