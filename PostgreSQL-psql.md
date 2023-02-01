### psql commands
* https://www.postgresql.org/docs/current/app-psql.html


### psql

* Tips https://psql-tips.org/psql_tips_all.html
* https://pgpedia.info/p/psql.html  
* https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/deploying_different_types_of_servers/using-databases
* https://computingforgeeks.com/install-postgresql-13-on-centos-rhel/
* https://www.cyberciti.biz/faq/install-and-setup-postgresql-on-rhel-8/
* https://computingforgeeks.com/how-to-install-postgresql-13-on-centos-7/

#### Install
```
sudo dnf install https://download.postgresql.org/pub/repos/yum/reporpms/EL-8-x86_64/pgdg-redhat-repo-latest.noarch.rpm
sudo dnf -qy module disable postgresql
sudo dnf repolist
sudo yum search postgresql13
sudo dnf install postgresql13 postgresql13-server
```
```
sudo yum module list | grep postgresql                                                                                                                             
postgresql           10 [d][e]       client, server [d]                       PostgreSQL server and client module                                                                                                                               
postgresql           13              client [i], server [d]                   PostgreSQL server and client module                                            

# w 10 jest [e] i nie da sie zainstalowac 13
sudo yum module install postgresql:13/server
sudo yum module list | grep postgresql                                                                                                                             
postgresql           10 [d]          client, server [d]                       PostgreSQL server and client module                                                                                                                               
postgresql           13 [e]          client [i], server [d]                   PostgreSQL server and client module                                            
# w 13 jest [e] i da sie zainstalowac 13
sudo yum module install postgresql:13/client
```
```
# Client version
psql --version
psql -V
locate bin/psql
```
```
# Server version
postgres --version
postgres -V
locate bin/postgres
sudo -u postgres psql
SELECT version();
SHOW server_version;
```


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

When you run psql, a startup file will be executed, sometimes called a profile file. You can place your psql commands in that startup file to customize your environment. Adding ON_ERROR_STOP to your profile will ensure that this setting is applied to all psql sessions:
```
$ $EDITOR ~/.psqlrc
```
\set ON_ERROR_STOP



You can forcibly override this and request psql to execute without a startup file using ``-X``


``ON_ERROR_STOP`` is one of some special variables that affects the way psql behaves. The full list is available at the following URL: https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-VARIABLES.

https://stackoverflow.com/questions/4480381/how-can-i-stop-a-postgres-script-when-it-encounters-an-error

### Using psql variables - user defined
```
\set tabname mytable
\set colname mycol
\set colval 'myval'

ALTER TABLE :tabname ADD COLUMN :colname text;
UPDATE :tabname SET :colname = :'colval';
```
```
psql -v tabname=mytab2 -f vartest.sql
```