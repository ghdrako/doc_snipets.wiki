* pymysql: A library that provides a Python interface for connecting to a MySQL database.
* SQLite3: A library that provides a Python interface for connecting to an SQLite database.
* psycopg2: A library that provides a Python interface for connecting to a PostgreSQL database.
* cx_Oracle


DB-API 2.0 specification described by PEP 249
* https://medium.com/@er.26yashiagarwal/python-database-api-beb8e61109cf
### Concepts of Python DB-API
1.  Connection Objects — Database Connections and Manage Transactions

* cursor(factory=Cursor)-The cursor method accepts a single optional parameter factory. If supplied, this must be a callable returning an instance of Cursor or its subclasses.

* commit()-This method commits the current transaction. If you don’t call this method, anything you did since the last call to commit() is not visible from other database connections. If you wonder why you don’t see the data you’ve written to the database, please check you didn’t forget to call this method.

* rollback()-This method rolls back any changes to the database since the last call to commit().

* close()-This closes the database connection. Note that this does not automatically call commit(). If you just close your database connection without calling commit() first, your changes will be lost!

2. Cursor Objects — Database Queries