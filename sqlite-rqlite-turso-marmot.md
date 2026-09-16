---
tags:
  - database
  - nosql
---

# Sqlite rqlite turso marmot

* https://joyofrails.com/articles/what-you-need-to-know-about-sqlite
* https://onfold.sh/blog/is-it-time-to-ditch-mysql-and-postgresql-for-sqlite
* [Sensible defaults for Sqlite](https://briandouglas.ie/sqlite-defaults/)
* Aaron Francis' "High Performance SQLite" course at https://highperformancesqlite.com/
* Stephen Margheim's "SQLite on Rails" - [the how and why of optimal performance](https://fractaledmind.github.io/2024/04/15/sqlite-on-rails-the-how-and-why-of-optimal-performance/) 
* Oldmoe - https://oldmoe.blog/
* https://wafris.org/blog/rearchitecting-for-sqlite

* https://gitlab.com/Screwtapello/sqlite-schema-diagram
* https://sqlite.org/quirks.html
* https://misfra.me/2022/sqlite-automatic-indexes/
* https://misfra.me/2021/editing-csv-files-with-sqlite/
* https://misfra.me/2021/storing-files-in-sqlite/
* https://sqlite.org/forum/forumpost/df285a4182688791

* https://www.compileralchemy.com/books/sqlite-internals/
* https://sqlite.org/docs.html
* https://sqlite.org/wal.html
* https://www.sqlite.org/fasterthanfs.html
#### Syntax diagram
* https://www.sqlite.org/syntaxdiagrams.html
#### JSONB in sqllite
* https://sqlite.org/forum/forumpost/fa6f64e3dc1a5d97
#### trade-offs:
* https://blog.wesleyac.com/posts/consider-sqlite
* https://fly.io/blog/all-in-on-sqlite-litestream/ 
#### Continous Replication to backet and restor to other dbfile
* https://litestream.io/getting-started/
#### Distributed
* https://github.com/rqlite/rqlite
* https://rqlite.io/
#### Vacume
* https://www.sqlite.org/dbstat.html
#### Commit
* https://www.sqlite.org/atomiccommit.html
### internals
* Btree index https://www.sqlite.org/src/artifact/620ab4c7235f4357
*  https://www.sqlite.org/wal.html
* [SQLite-locking](https://jellyfin.org/posts/SQLite-locking/)
### Tools
#### SQL Browser / Cli
* https://github.com/ZetloStudio/ZeQLplus
* https://sqlitestudio.pl/
* https://sqlitebrowser.org/
* https://dbgate.org/
* https://litecli.com/
#### Export Oracle schema to SQLite
* https://github.com/glgraca/ora2sqlite


#### Problem with ALTER in sqlite
* https://www.sqlite.org/lang_altertable.html#making_other_kinds_of_table_schema_changes
* https://simonwillison.net/2020/Sep/23/sqlite-advanced-alter-table/


SQLite does not function as a standalone server like Postgres or MySQL. SQLite is a library (written in C) that runs within the process of an application.

SQLite can be configured to run with Write-Ahead-Log (WAL) mode. With this mode enabled, SQLite creates and manages additional "semi-persistent" files: the shared memory file and the WAL file (`-shm` and `-wal`, respectively).

The capability that where SQLite files are replicated across a horizontally scaled cluster - exists in various products, including, but not limited to:
* [Turso](https://turso.tech/) a distributed database based on libSQL, an open-source fork of SQLite

* [rqlite](https://rqlite.io/) lightweight, user-friendly, distributed relational database built on SQLite
* [SQLiteCloud](https://docs.sqlitecloud.io/) a, distributed relational database system built on top of SQLite
* [LiteFS](https://fly.io/docs/litefs/) a distributed file system that transparently replicates SQLite databases.
* [LiteCluster](https://oldmoe.blog/2024/07/22/litecluster-replicated-leaderless-acid-compliant-high-availability-sqlite/) replicated, leaderless, ACID compliant SQLite
* [sqlite-rsync](https://sqlite.org/draft/rsync.html) - SQLite’s new add-on replication tool

SQLite supports one writer at a time. With WAL mode enabled, SQLite supports concurrency for reads—in other words, reads do not block other reads or writes, and writes do not block reads.

* https://blog.wesleyac.com/posts/consider-sqlite  - performance

SQLite dedicates a page in its docs to [why many small queries are efficient in SQLite](https://www.sqlite.org/np1queryprob.html). In a nutshell, since SQLite doesn’t need to query data over a network connection, it doesn’t have the same latency concerns from making many small queries as is the case for Postgres and MySQL

SQLite supports a number of [flags for modifying its behavior at compilation time](https://www.sqlite.org/compile.html).


#### Problems/disadventage of sqlite
* single writes
* [SQLite natively supports a limited set of ALTER TABLE commands](https://www.sqlite.org/lang_altertable.html#making_other_kinds_of_table_schema_changes), namely "rename table", "rename column", "add column", and "drop column"". For other, SQLite describes a recipes which includes temporarily disabling referential integrity and copying data to and from a temporary table. But, since schema changes are subject to the same one-writer restriction as your live application, you can imagine, running write-heavy migrations on a large and/or critical table may be very slow and may possibly require planned downtime.
* [SQLite is weakly typed](https://www.sqlite.org/quirks.html#flexible_typing): You can insert a string into a column defined as an integer. [datatypes work in SQLite](https://www.sqlite.org/datatype3.html).
* SQLite is [not considered fork-safe](https://www.sqlite.org/howtocorrupt.html#_carrying_an_open_database_connection_across_a_fork_). The key point is that open database connections cannot be safely carried across a fork.

The list goes on: there’s a whole page in the SQLite docs dedicated to its [quirks and gotchas](https://www.sqlite.org/quirks.html).

#### Adventages
* SQLite is portable - Move it from Windows to macOS, to a Linux CI/CD pipelines on Docker, to a Raspberry Pi, to a VPS, to a serverless function, it will work without any change.




SQLite stores data in a single file that is internally split into pages. By default, when you execute a query that changes data, SQLite will copy the page that is about to be modified. This copy is called a journal file.

This is done to ensure that if something goes wrong during the write operation, the database can be restored to its previous state, enforcing the [ACID](https://www.sqlite.org/transactional.html) properties of the SQLite.

When your write query is fully executed, SQLite will delete the previously created journal file.

The journal mode can be enabled by a single PRAGMA instruction and will persist once set on a database:
```
$ sqlite3 mydb.sqlite "PRAGMA journal_mode = wal"
```

#### Turso
SQLite to biblioteka, którą aplikacja linkuje bezpośrednio — nie ma osobnego serwera.
Każde połączenie z bazą to po prostu uchwyt do pliku (np. /data/myapp.db).
* Jeśli jedna aplikacja ma jeden wątek i wykonuje zapytania po kolei — wszystko jest proste.
* aplikacja ma wiele wątków,lub kilka procesów próbujących pisać do tego samego pliku .db w tym samym czasie, to wtedy SQLite musi koordynować dostęp — i właśnie tu pojawia się tzw. _single-writer limitation_. SQLite dopuszcza wielu czytających jednocześnie, ale tylko jednego piszącego.SQLite blokuje plik bazy danych w trybie zapisu.

SQL moze dzialac z wieloma watkami - używa się `sqlite3_threadsafe=1` i odpowiednich flag (`SQLITE_OPEN_FULLMUTEX` lub `SQLITE_OPEN_NOMUTEX`) Z wieloma procesami ale tylko jeśli systemowy plik locków działa poprawnie (na np. Linux/Unix).


Turso buduje warstwę sieciową nad SQLite — działa jak serwer SQLite, gdzie:
* Każdy klient łączy się przez sieć (HTTP/gRPC/WebSocket),
* Dane fizycznie są przechowywane w jednej lub wielu replikach SQLite,
* Turso zajmuje się synchronizacją, lockami, wersjami i replikacją.
Dzięki temu wiele aplikacji (czy “klientów”) może równocześnie pisać do tej samej bazy (lub jej replik) — bez konfliktów, które normalnie zatrzymałyby SQLite.

#### Marmot
* https://github.com/maxpert/marmot

Marmot v2 is a leaderless, distributed SQLite replication system built on a gossip-based protocol with distributed transactions and eventual consistency.


#### SQLCipher
* SQLCipher is an open source extension to SQLite that provides transparent 256-bit AES encryption of database files.
* https://github.com/sqlcipher
* https://www.zetetic.net/sqlcipher/
