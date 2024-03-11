* https://wiki.postgresql.org/wiki/Logical_Decoding_Plugins
### wal2json
* https://github.com/eulerto/wal2json
```
$ pg_recvlogical -d postgres --slot test_slot --create-slot -P wal2json
$ pg_recvlogical -d postgres --slot test_slot --start -o pretty-print=1 -o add-msg-prefixes=wal2json -f -

```