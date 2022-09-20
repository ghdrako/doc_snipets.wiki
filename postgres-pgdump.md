```
# dump all tables whose names start with emp in the ebk schema, except for the table named employee_log:
$ pg_dump  <db> -U <user> -t 'ebk.emp*' -T <schema>.employee_log  > db.sql


#To dump all schemas whose names start with east or west and end in gsm, excluding any schemas whose names contain the word test:
$ pg_dump -n 'east*gsm' -n 'west*gsm' -N '*test*' mydb > db.sql


# The same, using regular expression notation to consolidate the switches:
$ pg_dump -n '(east|west)*gsm' -N '*test*' mydb > db.sql

# To dump all database objects except for tables whose names begin with ts_:
$ pg_dump -T 'ts_*' mydb > db.sql

# To specify an upper-case or mixed-case name in -t and related switches, you need to double-quote the name; else it will be folded to lower case  # But double quotes are special to the shell, so in turn they must be quoted. 
$ pg_dump -t "\"MixedCaseName\"" mydb > mytab.sql


# To dump a database into a custom-format archive file:
$ pg_dump -Fc mydb > db.dump

# To dump a database into a directory-format archive:
$ pg_dump -Fd mydb -f dumpdir

# To dump a database into a directory-format archive in parallel with 5 worker jobs:
$ pg_dump -Fd mydb -j 5 -f dumpdi

```

#### Extract ddl
```
pg_dump -U <user_name> -h <host> <database> -s -t <table_or_view_names> -f <table_or_view_names>.sql
pg_dump -t 'schema-name.table-name' --schema-only database-name
pg_dump -d appdb -s -t city -t street  # generate ddl table city and street
pg_dump -d appdb -s                    # generate ddl all objects in appdb database


```