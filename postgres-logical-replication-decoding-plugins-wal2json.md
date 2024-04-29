* https://wiki.postgresql.org/wiki/Logical_Decoding_Plugins
### wal2json
* https://github.com/eulerto/wal2json
* https://github.com/eulerto/wal2json#readme
* https://www.postgresql.org/docs/current/datatype-pg-lsn.html

Changes can be consumed using the streaming protocol (logical replication slots) or by a special SQL API.

* format version 1 produces a JSON object per transaction. All of the new/old tuples are available in the JSON object. Also, there are options to include properties such as transaction timestamp, schema-qualified, data types, and transaction ids.

* format version 2 produces a JSON object per tuple. Optional JSON object for beginning and end of transaction. Also, there are a variety of options to include properties.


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

#### Drping slot
```
$ pg_recvlogical -d postgres --slot test_slot --drop-slot
```