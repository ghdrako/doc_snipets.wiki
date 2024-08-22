* https://stackoverflow.com/questions/10317114/postgresql-drop-table-doesnt-work


```
-- gets you the PID
SELECT pid, relname FROM pg_locks l JOIN pg_class t ON l.relation = t.oid AND t.relkind = 'r' WHERE t.relname = 'YOUR_TABLE_NAME'

-- what actually kills the PID ...it is select statement but it kills the job!
SELECT pg_terminate_backend(YOUR_PID_FROM_PREVIOUS_QUERY);
```
If PID is null:
* Check if PostgreSQL has a pending prepared transaction that's never been committed or rolled back:
```
SELECT database, gid FROM pg_prepared_xacts;
```
* If you get a result, then for each transaction gid you must execute a ROLLBACK from the database having the problem:
```
ROLLBACK PREPARED 'the_gid';
```
For further information, [click here](http://doc.nuxeo.com/display/KB/I+can%27t+delete+my+PostgreSQL+database).




Could not drop table. Could not reboot the database so tested a few things until this sequence worked :
* truncate table foo;
* drop index concurrently foo_something; times 4-5x
* alter table foo drop column whatever_foreign_key; times 3x
* alter table foo drop column id;
* drop table foo;

