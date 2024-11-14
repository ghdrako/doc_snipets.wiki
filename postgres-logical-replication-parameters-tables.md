```
wal_level=’logical’
max_wal_senders=10                    # greater than number of subscribers (or replicas)
max_replication_slots=10              # greater than number of subscribers (or replicas)
max_worker_processes=10               # greater than number of subscribers (or replicas)
max_logical_replication_workers       # greater than number of subscribers (or replicas)
max_sync_workers_per_subscription     # depends on number of tables being replicated
```

max_worker_processes > max_logical_replication_workers > max_sync_workers_per_subscription


Aditional parameter:
wal_receiver_timeout, wal_receiver_status_interval and wal_retrieve_retry_interval



#### max_sync_workers_per_subscription
* https://pgpedia.info/m/max_sync_workers_per_subscription.html

default:2

Controls the level of parallelism of the initial data copy during the subscription initialization or when new tables are added.
The synchronization workers workers used per subscription are taken from the pool of apply workers defined by [max_logical_replication_workers](https://pgpedia.info/m/max_logical_replication_workers.html).

Note that max_sync_workers_per_subscription may exceed [max_logical_replication_workers](https://pgpedia.info/m/max_logical_replication_workers.html) without causing an error or warning.

#### max_logical_replication_workers
* https://pgpedia.info/m/max_logical_replication_workers.html

default: 4