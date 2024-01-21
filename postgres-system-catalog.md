* postgresql.org/docs/14/catalogs.html

Metadata of all cluster objects (such as tables, indexes, data types, or functions) is stored in tables that belong to the system catalog. 
* Each database has its own set of tables (and views) that describe the objects of this database. 
* Several system catalog tables are common to the whole cluster; they do not belong to any partic-ular database (technically, a dummy database with a zero id is used), but can be accessed from all of them.