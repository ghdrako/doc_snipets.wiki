``-t`` - what table include
```
pg_dump -f users.sql -t forum.users -t forum.user_pk_seq forumdb
```
``-T`` - what table include
```
pg_dump -f users.sql -T forum.users -T forum.user_pk_seq forumdb
```
```
pg_dump -f posts.sql -t forum.posts -a -v forumdb
```
####  dump only the database schema without any data in it
```
pg_dump -s -f database_structure.sql forumdb
```

#### dump the database content without any DDL statement
```
pg_dump -a -f database_content.sql forumdb
```

If you migrate the content of the database to another engine, such as another relational database,
you should use options such as ``--inserts`` or ``--column-inserts`` to make the database backup
more portable.

#### Compression
pg_dump provides a special command-line option, -Z, which accepts an integer from 0 to 9 to
indicate a compression level for the backup to produce. The level 0 means no compression at all,
while 9 is the highest compression available.
```
pg_dump -f backup_forumdb_compressed.sql.gz -Z 9 forumdb
```
Compression can be applied to plain text (i.e., SQL) dumps, and to directory format, but not to
the tar output format.

#### Dump formats

All formats except plain SQL must be used with pg_restore for restoration and, therefore, are not suitable for manual editing.

Backup formats are specified by the -F command-line argument to pg_dump, which allows for one of the following values:
* c (custom) is the PostgreSQL-specific format within a single file archive.
* d (directory) is a PostgreSQL-specific format that’s compressed, where every object is split across different files within a directory.
* t (tar) is a .tar uncompressed format that, once extracted, results in the same layout as the one provided by the directory format

```
pg_dump -Fc --create -f backup_forumdb.backup forumdb
```
The produced output file is smaller in size than the plain SQL one and can’t be edited as text because it is binary. 