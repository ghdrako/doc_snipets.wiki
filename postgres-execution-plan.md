The execution of a plan starts from the leaves and ends at the root. This means that
the operation that is executed first will be on the line that has the rightmost offset. Of
course, a plan may contain several leaf nodes( start with `->`) that are executed independently.

* `bitmap index scan` - engine accesses the index and compiles the list of blocks that could contain needed records
* `bitmap heap scan` -  reads the actual blocks from the database - output from bitmap index scan
* `rechecks`
* `filter`
* `sequential scan`
