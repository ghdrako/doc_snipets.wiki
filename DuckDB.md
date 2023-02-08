[DuckDB](https://duckdb.org/) is an open source in-process SQL [OLAP](https://en.wikipedia.org/wiki/Online_analytical_processing) database management system. DuckDB can be thought of as “SQLite for analytics” - you can embed it in virtually any codebase and run it in virtually any environment with minimal complexity.

As an in-process database, DuckDB is a storage and compute engine that enables developers, data scientists and data analysts to power their code with extremely fast analyses using plain SQL. Additionally, DuckDB can analyze data wherever it lives, be it on your laptop or in the cloud.

DuckDB comes with a [command-line interface](https://duckdb.org/docs/api/cli) for rapid prototyping, and you can try DuckDB right now using the [hosted DuckDB shell](https://shell.duckdb.org/).

```
SELECT AVG(trip_distance) FROM 's3://yellow_tripdata_20[12]*.parquet'
SELECT * FROM '~/local/files/file.parquet'
SELECT * FROM dataframe
SELECT * FROM 'https://shell.duckdb.org/data/tpch/0_01/parquet/lineitem.parquet'
```
 Arrow tables, PostgreSQL databases or SQLite databases - DuckDB can directly query those too; no import required!


DuckDB can even treat pandas dataframes as DuckDB tables and query them directly.
```
import pandas as pd
import duckdb
mydf = pd.DataFrame({'a' : [1, 2, 3]})
print(duckdb.query("SELECT sum(a) FROM mydf;").fetchall())
```
DuckDB enables users to connect to powerful BI tools like Tableau, Looker, or Superset with standard ODBC or JDBC drivers. Additionally, DuckDB is available in Python, R, Javan, node.JS, Julia, C/C++, and WASM.