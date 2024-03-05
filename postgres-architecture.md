Cluster > Catalog > Schema > Table > Columns & Rows

So in both Postgres and the SQL Standard we have this containment hierarchy:

* A computer may have one cluster or multiple.
* A database server is a cluster.
* A cluster has [catalogs](https://en.wikipedia.org/wiki/Database_catalog). ( Catalog = Database )
* Catalogs have [schemas](http://www.postgresql.org/docs/current/static/ddl-schemas.html). (Schema = [namespace](https://en.wikipedia.org/wiki/Namespace) of tables, and security boundary)
* Schemas have [tables](https://en.wikipedia.org/wiki/Table_(database)).
* Tables have [rows](https://en.wikipedia.org/wiki/Row_(database)).
* Rows have values, defined by [columns](https://en.wikipedia.org/wiki/Column_(database)).
    Those values are the business data your apps and users care about such as person's name, invoice due date, product price, gamer’s high score. The column defines the [data type](https://en.wikipedia.org/wiki/Data_type) of the values (text, date, number, and so on).

Diagram showing nesting boxes representing how connecting on a port gets you to cluster (a database server) which contains one or more Catalogs (a database) each of which contains one or more Schemas (a namespace) each of which contains tables each of which has rows.

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/d89e7480-12a4-454e-803f-64c5a0079901)

#### PostgreSQL Process Architecture
* https://medium.com/@hnasr/postgresql-process-architecture-f21e16459907

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/50a78f94-12a7-4b3c-bdd5-0c946f925437)

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/0c8d5a37-c1bc-4629-9c41-86fc95f5410b)
