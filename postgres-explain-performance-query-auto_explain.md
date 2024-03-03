* https://www.depesz.com/tag/unexplainable/
* https://explain.depesz.com/
* https://pganalyze.com/docs/explain/setup/google_cloud_sql/01_auto_explain_check

The first row in the plan is always a node, and the other node rows are indented to the right and have an arrow
as a prefix **(->)**. The other lines in the plan provide information about the node they are **under**;
therefore, in the preceding example, the Sort Key row is additional information to the Sort node.

Another approach to distinguish node rows from additional information is to consider that **every
node line has the cost, rows, and width attributes in parentheses**.

Once you have discovered the nodes of the query, you have to find out the very first node, which
is usually the most indented one, and also the one with the **lowest startup cost**;
```
EXPLAIN ( FORMAT JSON ) SELECT * FROM categories;
```
outputs in  TEXT, XML, JSON, and YAML

JSON format provides not only a different structure to the query plan but also a different and more rich set of information. 

#### EXPLAIN ANALYZE
The ANALYZE mode of EXPLAIN enhances the command by effectively running the query to explain. It prints out the best plan to execute the query and it runs the query, also reporting back some statistical information.

While ``EXPLAIN`` can only estimate the costs of a node, the ``EXPLAIN ANALYZE`` provides feedback on the execution
time (expressed in milliseconds), the effective number of rows, and how many times a node has been executed (loops).

```
EXPLAIN ANALYZE SELECT * FROM posts;
```

``EXPLAIN ANALYZE`` can also be invoked by passing ANALYZE as an option to EXPLAIN, as follows:
```
EXPLAIN ( ANALYZE ) SELECT * FROM categories ORDER BY title DESC;
```
The option form of EXPLAIN ANALYZE is handy when you want to add other options to EXPLAIN,
as shown in the following subsection.

Explain opttions
* VERBOSE option
```
EXPLAIN (VERBOSE on) SELECT * FROM categories;
```
* SETTING option
```
SET work_mem TO '32MB';
EXPLAIN (SETTINGS on) SELECT * FROM posts ORDER BY created_on DESC;
```
* BUFFERS option
```
EXPLAIN (ANALYZE, BUFFERS on) SELECT * FROM posts;
```
* WAL option
```
EXPLAIN (ANALYZE on, WAL on, FORMAT yaml) INSERT INTO... 
```
#### auto_explain
auto-explain triggers when a running query is slower than a specif i ed thresh-old, and then dumps the execution plan of the query in the PostgreSQL logs. 

The auto-explain module is configured via a set of ``auto_explain`` parameter options that can be inserted in the PostgreSQL configuration (the ``postgresql.conf`` file), but you need to remember that in order to activate the module, you need to restart the cluster.

* https://www.postgresql.org/docs/current/auto-explain.html
```
test=# LOAD 'auto_explain';
test=# SET auto_explain.log_analyze TO on;
test=# SET auto_explain.log_min_duration TO 500;
```


session_preload_libraries = 'auto_explain';
