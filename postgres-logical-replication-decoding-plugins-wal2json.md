* https://wiki.postgresql.org/wiki/Logical_Decoding_Plugins
### wal2json
* https://github.com/eulerto/wal2json
* https://github.com/eulerto/wal2json#readme
```
postgressql.conf
wal_level = logical
max_replication_slots = 1
max_wal_senders = 1
```
```
pg_hba.conf

```
local  replication  myrep  <IP address>/0  trust
local  replication  myre                  trust
```
$ pg_recvlogical -d mydb --slot test_slot --create-slot -P wal2json
$ pg_recvlogical -d mydb --slot test_slot --start -o pretty-print=1 -o add-msg-prefixes=wal2json -f -

```
```
CREATE ROLE rep_user WITH LOGIN PASSWORD '******' REPLICATION;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO rep_user;
```