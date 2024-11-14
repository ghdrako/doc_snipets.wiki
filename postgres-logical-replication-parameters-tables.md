```
wal_level=’logical’
max_wal_senders=10                    # greater than number of subscribers (or replicas)
max_replication_slots=10              # greater than number of subscribers (or replicas)
max_worker_processes=10               # greater than number of subscribers (or replicas)
max_logical_replication_workers       # greater than number of subscribers (or replicas)
max_sync_workers_per_subscription     # depends on number of tables being replicated
```
```
max_worker_processes > max_logical_replication_workers > max_sync_workers_per_subscription
```





Aditional parameter:
wal_receiver_timeout, wal_receiver_status_interval and wal_retrieve_retry_interval

* `max_replication_slots` sets the maximum number of replication slots that can be created on the server. A replication slot is a named, persistent reservation for a replication connection to send WAL data to a replica.
* `max_wal_senders sets` the maximum number of simultaneously connected WAL sender processes. WAL sender processes are used to stream the WAL from the primary server to the replica.
* `wal_sender_timeout` sets the maximum time, in milliseconds, that a WAL sender waits for a response from the replica before giving up and reconnecting.
* `wal_receiver_timeout sets` the maximum time, in milliseconds, that a replica waits for WAL data from the primary database before timing out.
* `log_replication_commands`, when set to on, runs the replication-related SQL statements.


#### max_sync_workers_per_subscription
* https://pgpedia.info/m/max_sync_workers_per_subscription.html

default:2

Controls the level of parallelism of the initial data copy during the subscription initialization or when new tables are added.
The synchronization workers workers used per subscription are taken from the pool of apply workers defined by [max_logical_replication_workers](https://pgpedia.info/m/max_logical_replication_workers.html).Currently, there can be only one synchronization worker per table. 

Note that max_sync_workers_per_subscription may exceed [max_logical_replication_workers](https://pgpedia.info/m/max_logical_replication_workers.html) without causing an error or warning.

#### max_logical_replication_workers
* https://pgpedia.info/m/max_logical_replication_workers.html

default: 4

Specifies maximum number of workers to replicate table data between publisher and subscriber. It includes leader apply workers, parallel apply workers, and table synchronization workers.