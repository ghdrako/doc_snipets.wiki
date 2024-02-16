
#### Indexing for constraints
When you declare a ``unique`` constraint, a ``primary key`` constraint or an ``exclusion constraint`` PostgreSQL creates an index for You. 

#### Index Access Methods
PostgreSQL implements several index Access Methods. An access method is a generic algorithm with a clean API that can be implemented for compatible data types. Each algorithm is well adapted to some use cases,

#### Index types
* **Balanced Tree (B-Tree)** -  default index PostgreSQL uses. Along with _equal-to(=)_ BTREE works well with the below operators as well:
  * ``<``
  * ``>``
  * ``<=``
  * ``>=``
  * ``IS NULL``
  * ``IS NOT NULL``
  * ``BETWEEN``
  * ``IN``

B-tree indexes can also be used to retrieve data in sorted order.
* **hash index** -  this index is built on the result of a 32-bit hash function for the value of the column(s). It is important to note that the hash index can be used only for equality operators, not for range nor disequality operators. In fact, being an index built on a hash function, the index cannot compare two hash values to understand their ordering; only the equality (which produces the very same hash value) can be evaluated.
* **Block Range Index (BRIN)** is a particular type of index that is based on the range of values in data blocks on storage. The idea is that every block has a minimal and maximal value, and the index then stores a couple of values for every data block on the storage. When a particular value
is searched from a query, the index knows in which data block the values can be found, but all the tuples in the block must be evaluated.
* **Generalized Inverted Index (GIN)** is a type of index that instead of pointing to a single tuple points to multiple values, and to some extent, to an array of values. Usually, this kind of index is used in full-text search scenarios, where you are indexing a written text where there are multiple duplicated keys (for example, the same word or term) that point to different places (for example, the same word in different phrases and lines).
  * GINis designed for handling cases where the items to be indexed are com-posite values, and the queries to be handled by the index need to search for element values that appear within the composite items. For example, the items could be documents, and the queries could be searches for docu-ments containing speci??c words.
  * Gin indexes are “inverted indexes” which are appropriate for data values that contain multiple component values, such as arrays. An inverted index contains a separate entry for each component value. Such an index can efficiently handle queries that test for the presence of speciffc component values.
  * The GIN access method is the foundation for the PostgreSQL Full Text Search support.
* **Generalized Index Search Tree (GIST)**, which is a platform on top of which new index types can be built. The idea is to provide a pluggable infrastructure where you can define operators and features that can index a data structure.Its implementation in PostgreSQL allows support for 2-dimensional data types such as the geometrypointor therang?data types. Those data types don’t support a total order and as a consequence can’t be indexed properly in a B-tree index.
* **Spaced Partitioned gist SP-GIST**, a spatial index used in geographical applications.SP-GiSTindexes are the only PostgreSQL index access method imple-mentation that support non-balanced disk-based data structures, such as quadtrees, k-d trees, and radix trees (tries). This is useful when you want to index 2-dimensional data with very di?ferent densities. 
* **Bloom filters** is a space-efficient data structure that is used to test whether an element is a member of a set. In the case of an index access method, it allows fast exclusion of non-matching tuples via signatures whose size is determined at index creation. This type of index is most useful when a table has many attributes and queries test arbitrary combinations of them. A traditional B-tree index is faster than a Bloom index, but it can require many B-tree indexes to support all possible queries where one needs only a single Bloom index. Note however that Bloom indexes only support equality queries, whereas B-tree indexes can also perform inequality and range searches.
  * The Bloom filter index is implemented as a PostgreSQL extension starting in PostgreSQL 9.6, and so to be able to use thisaccess methodit’s necessary to first ``create extension bloom``.

Both Bloom indexes and BRIN indexes are mostly useful when covering mutliple columns. In the case of Bloom indexes, they are useful when the queries themselves are referencing most or all of those columns in equality comparisons.

```
CREATE [ UNIQUE ] INDEX [ CONCURRENTLY ] [ [ IF NOT EXISTS ] name ] ON [
ONLY ] table_name [ USING method ]
( { column_name | ( expression ) } [ COLLATE collation ] [ opclass ] [
ASC | DESC ] [ NULLS { FIRST | LAST } ] [, ...] )
[ INCLUDE ( column_name [, ...] ) ]
[ WITH ( storage_parameter = value [, ... ] ) ]
[ TABLESPACE tablespace_name ]
[ WHERE predicate ]
```

It is possible to store an index in another tablespace than that of the underlying table, and this can be useful to store important indexes in faster storage.

* ``INCLUDE`` clause allows you to specify some extra columns of the underlying table that are
going to be stored in the index, even if not indexed. The idea is that if the index is useful for an
index-only scan, you can still get extra information without the trip to the underlying table. Of
course, having a covering index (which is the name of an INCLUDE clause index) means that the
index is going to grow in size and, at the same time, every tuple update could require extra index
update effort.
* ``USING`` clause allows the specification of the type of index to be built, and if none is specified, the default B-Tree is used.
* ``CONCURRENTLY`` clause allows the creation of an index in a concurrent way: when an index is
in its building phase, the underlying table is locked against changes so that the index can finish
its job of indexing the tuple values. In a concurrent index creation, the table allows changes even
during index creation, but once the index has been built, another pass on the underlying table is
required to “adjust” what has changed in the meantime.


```
CREATE INDEX CONCURRENTLY index_name ON table_name using btree (column);
```

### Advenced indexes
*  Multicolumn indexes 
* Indexes and ORDER BY 
* Combining multiple indexes 
* Unique indexes 
* Indexes on expressions 
* Partial indexes 
* Partial unique indexes 
* Index-only scans

### Index information
```
SELECT relname, relpages, reltuples,
i.indisunique, i.indisclustered, i.indisvalid,
pg_catalog.pg_get_indexdef(i.indexrelid, 0, true)
FROM pg_class c JOIN pg_index i on c.oid = i.indrelid
WHERE c.relname = 'posts';
```

The ``pg_get_indexdef()`` special function provides a textual representation of the ``CREATE INDEX`` statement used to produce every index and can be very useful to decode and learn how to build complex indexes.


To improve these filtering operations, using the ``WHERE`` clause, postgres keeps statistics about the selectivity of the values contained per table
column. This information is stored in the ``pg_statistics`` catalog, and  there is a more human-readable view called ``pg_stats``.

```
SELECT
attname AS “column_name”,
n_distinct AS “distinct_rate”,
array_to_string(most_common_vals, E’\n’) AS
“most_common_values”,
array_to_string(most_common_freqs, E’\n’) AS
“most_common_frequencies”
FROM pg_stats
WHERE tablename = ‘address’
AND attname = ‘postal_code’;
```


* The ``distinct_rate`` shows the proportion of distinct values versus the total rows. In the case of a unique value column, such as the Primary Key, this rate is 100%, and it is represented with the value -1. The table column from the example is near -1, meaning almost all the values are distinct.
* The ``most_common_values`` gives insight into the postal_code values that repeat the most. In this case, four values: null, 22474, 9668, and 52137.
* Finally, the ``most_common_frequencies`` shows the frequency of each of the most common values, the nulls are 0.66% of the total values, and each of the other values represents 0.33% of the total values from the sample.

We can verify the information the next way:
```
pagila=# WITH total AS (SELECT count(*)::numeric
cnt FROM address)
SELECT
postal_code, count(address.*),
round(count(address.*)::numeric * 100 /
total.cnt, 2) AS “percentage”
FROM address, total
GROUP BY address.postal_code, total.cnt
HAVING count(address.*) > 1
ORDER BY 2 DESC;
```
### Invalidating an index

You need to invalidate an index as an administrator user, even if you are the user that created the index. This is due to the fact that you need to manipulate the system catalog, which is an activity restricted to administrator users only.

```
UPDATE pg_index SET indisvalid = false
WHERE indexrelid = ( SELECT oid FROM pg_class
WHERE relkind = 'i'
AND relname = 'idx_author_created_on' );
```
Index is then marked as ``INVALID`` to indicate that PostgreSQL will not ever try to consider it for its execution plans. You can, of course, reset the index to its original status, making the same update as the preceding and setting the indisvalid column to a true value.

### Rebuilding an index
```
REINDEX [ ( option [, ...] ) ] { INDEX | TABLE | SCHEMA | DATABASE | SYSTEM } [ CONCURRENTLY ] name
where option can be one of:
CONCURRENTLY [ boolean ] – Reindex can be created
concurrently online
TABLESPACE new_tablespace – Reindexing could be
done in new tablespace
VERBOSE [ boolean ] – Logs will be printed while
reindexing
```

```
REINDEX [ ( VERBOSE ) ] { INDEX | TABLE | SCHEMA | DATABASE | SYSTEM } [CONCURRENTLY ] name
```

```
REINDEX TABLE payment;
```
You can decide to rebuild a single index by means of the INDEX argument followed by the name of
the index, or you can rebuild all the indexes of a table by means of the TABLE argument followed,
as you can imagine, by the table name.
Going further, you can rebuild all the indexes of all the tables within a specific schema by means
of the SCHEMA argument (followed by the name of the schema) or the whole set of indexes of a
database using the DATABASE argument and the name of the database you want to reindex. Lastly,
you can also rebuild indexes on system catalog tables by means of the SYSTEM argument.
You can execute REINDEX within a transaction block but only for a single index or table, which
means only for the INDEX and TABLE options. All the other forms of the REINDEX command cannot
be executed in a transaction block.
The CONCURRENTLY option prevents the command from acquiring exclusive locks on the underlying
table in a way similar to that of building a new index.

### Indexing strategy
check for time spent doing sequential scans of your data, with a filtr step, as that’s the part that a proper index might be able to optimize.