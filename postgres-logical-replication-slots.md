Logical decoding outputs data changes as a stream. That stream is called a [logical replication slot](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS).
* Each slot has one output plugin (you choose which).
* Each slot provides changes from only one database.
* But a single database can have multiple slots.
* Each data change is normally emitted once per slot.
* However, if the Postgres instance restarts, a slot may re-emit changes. Your consumer needs to handle that situation.
* An unconsumed slot is a **threat to your Postgres instance’s availability**. If a slot’s stream isn’t being consumed, Postgres will hold on to all the WAL files for those unconsumed changes. This can lead to storage full or transaction ID wraparound.