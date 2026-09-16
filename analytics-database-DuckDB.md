---
tags:
  - architecture
  - database
  - nosql
---

# Analytics database DuckDB

* https://duckdb.org
* https://www.infoq.com/articles/analytical-data-management-duckdb/
* https://www.youtube.com/watch?v=egN4TwVyJss
* https://labs.quansight.org/blog/duckdb-when-used-to-frames
* https://labs.quansight.org/blog/duckdb-when-used-to-frames_part2

#### Geospatial extension
* https://duckdb.org/docs/stable/extensions/spatial/overview.html
* https://overturemaps.org/
```
install spatial; 
load spatial;
```

#### Query json
* https://www.pgrs.net/2024/03/21/duckdb-as-the-new-jq/

Project with duckdb
* https://github.com/davidgasquez/awesome-duckdb
```
% curl 'https://api.github.com/orgs/golang/repos' > repos.json
% duckdb -c \
  "select license->>'key' as license, count(*) as count \
  from 'repos.json' \
  group by 1 \
  order by count desc"
┌──────────────┬───────┐
│   license    │ count │
│   varchar    │ int64 │
├──────────────┼───────┤
│ bsd-3-clause │    23 │
│ apache-2.0   │     5 │
│              │     2 │
└──────────────┴───────┘
```



[DuckDB](https://duckdb.org/) is an open source in-process SQL [OLAP](https://en.wikipedia.org/wiki/Online_analytical_processing) database management system. DuckDB can be thought of as “SQLite for analytics” - you can embed it in virtually any codebase and run it in virtually any environment with minimal complexity.

As an in-process database, DuckDB is a storage and compute engine that enables developers, data scientists and data analysts to power their code with extremely fast analyses using plain SQL. Additionally, DuckDB can analyze data wherever it lives, be it on your laptop or in the cloud.

DuckDB functions as a library linked directly to the application process, boasting a small footprint and no dependencies and allowing developers to easily integrate a SQL engine for analytics.


#### command-line client
DuckDB comes with a [command-line interface](https://duckdb.org/docs/api/cli) for rapid prototyping, and you can try DuckDB right now using the [hosted DuckDB shell](https://shell.duckdb.org/).

```
SELECT AVG(trip_distance) FROM 's3://yellow_tripdata_20[12]*.parquet'
SELECT * FROM '~/local/files/file.parquet'
SELECT * FROM dataframe
SELECT * FROM 'https://shell.duckdb.org/data/tpch/0_01/parquet/lineitem.parquet'
```
 Arrow tables, PostgreSQL databases or SQLite databases - DuckDB can directly query those too; no import required!
```
SELECT * FROM userdata.parquet;
```
If a table with a specific name is not found, we search for other entities with that name, such as a Parquet file, directly executing queries on it.


#### Python
```
pip install duckdb
```

DuckDB can even treat pandas dataframes as DuckDB tables and query them directly.
```
import pandas as pd
import duckdb
mydf = pd.DataFrame({'a' : [1, 2, 3]})
print(duckdb.query("SELECT sum(a) FROM mydf;").fetchall())
```

```
import duckdb
duckdb.sql('LOAD httpfs')
duckdb.sql("SELECT * FROM 'https://github.com/duckdb/duckdb/blob/master/data/parquet-testing/userdata1.parquet'").df()
```
DuckDB is imported as a Python package, an extension is loaded to enable communication with HTTPS resources, and a Parquet file is read from a URL and converted back to a Panda DataFrame (DF).

The `LOAD httpfs` call illustrates how DuckDB can be expanded with plugins.

#### Integration
* https://duckdb.org/docs/extensions/official_extensions
* [postgres](https://duckdb.org/docs/extensions/postgres)
* [excel](https://duckdb.org/docs/extensions/excel)
* [json](https://duckdb.org/docs/extensions/json)


DuckDB enables users to connect to powerful BI tools like Tableau, Looker, or Superset with standard ODBC or JDBC drivers. Additionally, DuckDB is available in Python, R, Javan, node.JS, Julia, C/C++, and WASM.

DuckDB is optimized for read operations and can also perform updates in a transactional ACID-compliant fashion. It stores data in a compressed columnar format, which provides the best performance for large-scale aggregations.

DuckDB has a vectorized query engine, enabling small batches of data to be analyzed simultaneously via processors supporting SIMD (Simultaneous Instruction on Multiple Data). These small batches are optimized for locality to the CPU, utilizing the L1/L2/L3 caches which have the lowest latency, as opposed to only using main memory.

The SQL engine is extremely thoroughly tested and aims to support PostgreSQL-style SQL, along with some special analytical functions and custom syntax that’s helpful for analysts. You get [window functions](https://duckdb.org/docs/sql/window_functions), [statistical sampling](https://duckdb.org/docs/sql/samples), a good [math library](https://duckdb.org/docs/sql/functions/numeric), and even support for [working with nested data](https://duckdb.org/docs/sql/functions/nested).


#### Create database
```
duckdb mydb.db
```

#### Import data from csv
* https://duckdb.org/docs/stable/sql/statements/create_table.html

```
create table customer_profile as select * from read_csv_auto('customer_profile_dataset.csv');
show tables;
describe customer_profile;
explain select ...;
Create table purchase_by_day AS (SELECT product_id, purchase_date, date_trunc('day', purchase_date) AS purchase_day FROM purchase_history PARTITION_BY (purchase_day));   -- tworzy oddzielne partycje na date - kazda data odzielna partycja
describe purchase_by_day;
select * from purchase_by_day where purchase_day = '2025-06-11';  -- nie skanuje calej tabeli tylko partycje z danymi

```

#### Using duckdb to transfer data to postgresql
To import from a Salesforce Bulk Export CSV (for example) into a postgres table is a few lines of SQL

``` INSERT INTO pgdb.accounts ( id, created_at, updated_at ) SELECT "Id", "CreatedDate"::TIMESTAMP, "UpdatedDate"::TIMESTAMP FROM read_csv('/path/to/file.csv') WHERE "Id" NOT IN (SELECT id FROM pgdb.accounts) ```

The path can be in a cloud storage provider as well, which is really nice. You can do updates which join from the postgres db or the other CSV files (or a MySQL database) as well. The data transforms (casting to timestamp, uuid, etc.) have been super handy along with all the other SQL niceties that you get

#### Visualize and share your data. All in SQL. Powered by DuckDB. 
* https://github.com/taleshape-com/shaper