The execution of a plan starts from the leaves and ends at the root. This means that
the operation that is executed first will be on the line that has the rightmost offset. Of
course, a plan may contain several leaf nodes( start with `->`) that are executed independently.

* `bitmap index scan` - engine accesses the index and compiles the list of blocks that could contain needed records
* `bitmap heap scan` -  reads the actual blocks from the database - output from bitmap index scan
* `rechecks`
* `filter`
* `sequential scan`

### settings influence the planner
```
# - Planner Method Configuration -
#enable_async_append = on
#enable_bitmapscan = on
#enable_gathermerge = on
#enable_hashagg = on
#enable_hashjoin = on
#enable_incremental_sort = on
#enable_indexscan = on
#enable_indexonlyscan = on
#enable_material = on
#enable_memoize = on
#enable_mergejoin = on
#enable_nestloop = on
#enable_parallel_append = on
#enable_parallel_hash = on
#enable_partition_pruning = on
#enable_partitionwise_join = off
#enable_partitionwise_aggregate = off
#enable_seqscan = on
#enable_sort = on
#enable_tidscan = on
#enable_group_by_reordering = on
```
This settings should only be used to speed up individual queries and not turn off things globally.

partition-wise operations are turned off by default. This is done to reduce planning time. However, if you happen to run excessive analytic queries, it can make a lot of sense to turn those settings on.