* https://www.postgresql.org/about/news/postgresql-17-released-2936/
Improvments:
* One of the standout improvements is the new memory management system for vacuum processes, which reduces memory usage by up to 20 times, accelerating operations and freeing resources.
* High-concurrency workloads also beneﬁt from up to twice the write throughput, thanks to optimisations in write-ahead log (WAL) processing. *
* PostgreSQL 17 introduces a streaming I/O interface, speeding up sequential scans and ANALYZE operations.
* Expanded JSON capabilities, including the new JSON_TABLE function, which converts JSON data into relational tables. 
* Adds support for parallel BRIN index builds and SIMD (single instruction/multipledata) to boost computational performance.
* The update enhances bulk data exports, with the COPY command offering up to double the speed for large exports. A new ON_ERROR option allows imports to continue despite insert errors, streamlining data migration 
* Introduces a new TLS option (sslnegotiation) for direct handshakes using ALPN, while the pg_maintain role grants users maintenance permissions without full superuser access. 
* Backup capabilities are expanded, with pg_basebackup supporting incremental backups and the new pg_combinebackup utility enabling full backup reconstruction. 
* Monitoring tools are bolstered with EXPLAIN now tracking local I/O times.