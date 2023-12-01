* https://www.postgresql.org/docs/current/pgupgrade.html
```
pg_upgrade --clone
```
```
pg_upgrade --link  # use hardlink to migration
```

Reflinks are like a snapshot of a file. The old cluster will be preseved and the new cluster have only a point to old data plus the changed data incrementaly. If you need to start old cluster again,no problem. To use, you need a filesystem that supports reflinks and use pg_upgrade –clone instead –link.


* ``pg_upgrade with –link`` option, that use *hardlinks*.
* ``pg_upgrade with –clone`` option uses *reflinks*, that are a different approach but requires that filesystem have reflinks enabled (``mkfs.xfs -m reflink=1``)