A PostgreSQL extension is a set of SQL objects that you can add to PostgreSQL
catalogs. Installing and enabling an extension can be done at run-time, making
deploying extensions as simple as typing a single SQL command. Any SQL object can be part of an extension in example (Stored procedures
,Data type, Operator, operator class, operator family,Index access method)
#### Managing extensions 
Every extension is managed at a **database level**, meaning that every database that needs an extension must manage such an extension life cycle. In other words, **there is no per-cluster way of managing an extension and applying it to every database within the cluster**.
Extensions are mainly managed by three SQL statements: ``CREATE EXTENSION, DROP EXTENSION, and ALTER EXTENSION,`` to respectively install an extension in a database, remove the extension from the database, and modify extension attributes or upgrade them.

#### Creating own extension
* https://www.postgresql.org/docs/current/static/extend-pgxs.html
```
CREATE EXTENSION [ IF NOT EXISTS ] extension_name  
   [ WITH ] [ SCHEMA schema_name ]  
            [ VERSION version ]  
            [ CASCADE ]
```
If the extension depends on any other extension, the ``CASCADE`` option allows the system to automatically execute a recursive CREATE EXTENSION for the dependency. You can decide which schema the extension objects must be placed into, and of course, that makes sense only for such extensions that can be relocated.

You will need to prepare the following files:
* Makefile, if you need to “build” your files, which is mostly necessary when writing an extension in C
* Control file, to describe the extension properties
* SQL script that is played to install the extension objects, such as tables, views, functions, stored procedures, operators, data types, etc.
* SQL upgrade scripts to go from one version to the next



#### Install
t is possible to check whether an extension has already been made available to
your PostgreSQL instance with the following SQL query:
```
table pg_available_extensions;
```
To make pg_trm installable in PostgreSQL we have to install the proper contrib package
```
$ sudo apt-get install postgresql-contrib-14
```

```
create extension pg_trgm;
```
list the object contained in the pg_trgm extension
```
 \dx+ pg_trgm
```