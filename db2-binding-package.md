---
tags:
  - database
  - db2
  - ibm
---

# Db2 binding package

```
su - db2inst
db2 "connect to duc7vt user xyz"
id
cd sqllib/bnd
db2 bind ./@ddcsmvs.lst blocking all grant public sqlerror continue
db2 termin
```