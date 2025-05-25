creates a replication slot named test_slot using the wal2json plugin.
```
SELECT 'start' FROM pg_create_logical_replication_slot('test_slot', 'wal2json');
```

query to observe the messages that have been published to it:
```
SELECT * FROM pg_logical_slot_get_changes('test_slot', NULL, NULL, 'pretty-print', 'on');
```

To test the plug-in run `pg_recvlogical` from the command-line. The command is available with an installation of PostgreSQL. Use the host and port from your deployment, and the database and slot name you created through the API,
```
PGSSLMODE=require pg_recvlogical -d <DATABASE NAME> -U repl -h <HOST> -p <PORT> --slot <SLOT NAME> --start -o pretty-print=1 -f -
```



wal2json has several limitations when used with PostgreSQL, primarily related to its processing of large transactions and the nature of logical decoding. Here's a breakdown:
1. Large Transactions:
  * Memory Limit:     wal2json, by default, **processes entire transactions at once**. **If a transaction is larger than 1 GB (or the configured memory limit), it can lead to out-of-memory errors, according to PostgreSQL.** 
  * Chunking: To address this, wal2json offers the **write-in-chunks option**. However, this option results in a non-well-formed JSON output, requiring clients to handle parsing and stitching together the chunks. 
  * Performance Degradation: Very large transactions can also cause wal2json performance to degrade significantly, with throughput decreasing as the number of changes processed increases, [according to GitHub](https://github.com/eulerto/wal2json/issues/133). 

2. Logical Decoding Restrictions:
  * Excluded Operations: Logical decoding, which wal2json relies on, has limitations regarding what it replicates, including schema/DDL changes, sequences, TRUNCATE statements, and Large Objects, [according to IBM](https://cloud.ibm.com/docs/databases-for-postgresql?topic=databases-for-postgresql-wal2json). 
  * TOAST Columns: Logical decoding may not include unchanged TOAST columns (e.g., long text fields) for performance reasons. 
  * Overhead: Enabling wal_level to logical to use wal2json increases the size of WAL files, potentially requiring more disk space. 

3. Other Considerations:
  * HA Switchover:   During a controlled HA switchover, it's possible for replication events to be delivered multiple times. Downstream applications must be able to handle this. 
  * Replication Slots: Creating logical replication slots and not having consumers consume the changes can lead to disk space exhaustion as PostgreSQL continues to collect WAL logs. 
  * Monitoring: It's crucial to monitor replication slots to ensure they are not consuming excessive disk space and to check if there are active consumers.



format 1 writes the entire transaction to a single buffer, and that buffer has a 1 GB limit. This limitation can cause issues with large transactions, potentially leading to errors or slow performance.