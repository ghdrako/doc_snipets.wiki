* postgresql.org/docs/14/catalogs.html

Metadata of all cluster objects (such as tables, indexes, data types, or functions) is stored in tables that belong to the system catalog. 
* Each database has its own set of tables (and views) that describe the objects of this database. 
* Several system catalog tables are common to the whole cluster; they do not belong to any partic-ular database (technically, a dummy database with a zero id is used), but can be accessed from all of them.

Names of all system catalog tables begin with pg_, like in pg_database. Column names start with a three-letter prefix that usually corresponds to the table name, like in datname.
In all system catalog tables, the column declared as the primary key is called oid (object identif i er); its type, which is also called oid, is a 32-bit integer.

* `pg_catalog` is used for system catalog tables.
* `information_schema` provides an alternative view for the system catalog as defined by the sql standard.
* `pg_toast` is used for objects related to TOAST
* `pg_temp` comprises temporary tables. Although dif f erent users create temporary tables in different schemas called pg_temp_N, everyone refers to their objects using the pg_temp alias.


`search_path` parameter is implicitly extended with pg_catalog and (if necessary) pg_temp schemas.