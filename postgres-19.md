* https://www.postgresql.org/docs/19/release-19.html

* [REPACK](https://postgresweekly.com/link/193098/be37fb2811) reclaims bloat and can reorder a table to match an index, and REPACK (CONCURRENTLY) does it without blocking reads or writes until the final swap. It supersedes VACUUM FULL and CLUSTER (which remain for compatibility). https://www.snowflake.com/en/blog/engineering/postgres-19-repack-table-bloat/

* For developers, [INSERT ... ON CONFLICT DO SELECT](https://postgresweekly.com/link/193099/be37fb2811) handles 'get or create' in one round trip, COPY can output JSON, and window functions gain IGNORE NULLS.

* The [pg_plan_advice](https://postgresweekly.com/link/193100/be37fb2811) extension lets you experiment with and guide plan choices, and [pg_stash_advice](https://postgresweekly.com/link/193101/be37fb2811) applies advice automatically by query ID, so you can fix a slow plan without changing your app.

* Logical replication can be turned on without a restart, [sequences can now be replicated](https://postgresweekly.com/link/193102/be37fb2811), and [WAIT FOR LSN](https://postgresweekly.com/link/193103/be37fb2811) gives read-your-writes consistency on sta