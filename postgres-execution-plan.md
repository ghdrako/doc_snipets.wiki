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

### genetic query optimization
Genetic Query Optimization (GEQO)

PostgreSQL will approach this problem just like a traveling salesman problem and encode the possible joins as integer strings. For example, 4-1-3-2 means joining 4 and 1 first, then 3, and then 2. The numbers represent the relations’ IDs.
First, the genetic optimizer will generate a random set of plans. Those plans are then inspected. The bad ones are discarded, and new ones are generated based on the genes of the good ones. This way, potentially even better plans are generated. This process can be repeated as often as desired.

GEQO can be turned on and off by adjusting the geqo variable, as shown in the following lines of code:
```
test=# SHOW geqo;
 geqo
------
 on
(1 row)
test=# SET geqo TO off;
```
The listing shows how GEQO can be turned on and off. By default, the geqo variable kicks in if a statement exceeds a certain level of complexity, which is controlled by the following variable:
```
test=# SHOW geqo_threshold ;
 geqo_threshold
----------------
 12
(1 row)
```
If your queries are so large that you start to reach this threshold, it certainly makes sense to play with this setting to see how plans are changed by the planner if you change those variables.As a general rule, however, I would suggest avoiding GEQO for as long as possible and trying to fix things first by attempting to somehow fix the join order by using the ``join_collapse_limit`` variable. Note that every query is different, so it certainly helps to experiment and gain more experience by learning how the planner behaves under different circumstances.