---
tags:
  - database
  - oracle
---

# Oracle multitenant cdb pdb

Czy baza jest cdb
```
SELECT CDB FROM V$DATABASE;
```
W jakim kontenerze jestem
```
SHOW CON_NAME;
```

Możliwe wyniki:
* CDB$ROOT → jesteś w głównym kontenerze (systemowym)
* PDB$SEED → szablon, tylko do odczytu
* PDB1, ORCLPDB, itd. → jesteś w użytkowej PDB, tu tworzysz zwykłych userów

```
SELECT CON_ID, NAME, OPEN_MODE, RESTRICTED FROM V$PDBS;
SHOW PDBS;
```