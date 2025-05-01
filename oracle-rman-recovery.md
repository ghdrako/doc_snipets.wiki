Most common recovery scenarios
* Incomplete recovery of an entire database
* Complete database recovery with zero data loss
* Recovery of corrupted or missing control files due to loss of all control file copies
* Datafile-level and tablespace-level recovery
* Tablespace point-in-time recovery
* Recovery of a single table or table partition
* Recovery of one or more database blocks
* Recovery of a lost, damaged, or missing SPFILE
* Loss of one or more online redo log members
* Loss of an entire online redo log group (especially the current group!)
* Complete disaster recovery when the entire database—all datafiles, control file copies, and SPFILE—is lost
* Hardware, firmware, or software failures (including partial or complete loss of an Oracle Clusterware, Grid Infrastructure, or database home and related binary files)

### Test recovery scenario 
Test without actually performing the recovery operation.
```
RMAN> RESTORE DATABASE VALIDATE;
RMAN> RESTORE ARCHIVELOG ALL VALIDATE;
```

```
SQL> SELECT name,item,sofar,total FROM v$recovery_progress;
```