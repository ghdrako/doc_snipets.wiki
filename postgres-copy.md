## Copy
```
copy (select * from customers limit 5) to stdout with csv header;
```
COPY command is very efficient in bulk loading of data

COPY has two main operating modes:
* ``COPY TO`` pulls data out of a table and sends it to a file on the filesystem or to another external application or process.
* ``COPY FROM`` loads data from a file on the filesystem or an external application and inserts it into a specified table.

When dealing with external files or programs, the COPY command requires ``superuser`` privileges (or at least for the user to belong to the ``pg_write_server_files`` group).

```
COPY forum.categories TO '/tmp/categories.backup.txt';
COPY forum.categories TO '/tmp/categories.csv' WITH ( HEADER on, DELIMITER ';' );
COPY forum.categories TO '/tmp/categories.csv' WITH ( FORMAT csv );
#  COPY TO does not allow for a WHERE clause, but it is possible to copy from a query
COPY
( SELECT * FROM forum.categories
WHERE pk % 2 = 1 )
TO '/tmp/categories.odd.csv'
WITH (FORMAT csv);

# Send data to external program
COPY forum.categories TO PROGRAM $CODE$ awk '{print $2;}' > /tmp/titles.txt $CODE$;
```

```
COPY forum.categories_reloaded FROM '/tmp/categories.csv' WITH (FORMAT csv);
COPY forum.categories_reloaded FROM '/tmp/categories.csv' WITH (FORMAT csv) WHERE pk % 2 = 1;
#  Load data generating by bash script
COPY forum.categories_reloaded
FROM PROGRAM $CODE$
/bin/bash -c 'for i in {1..10}; do echo "$i,Title$i,A generated row";
done' $CODE$
WITH (FORMAT csv);
```

COPY is not usable by unprivileged users. To deal with this, psql provides its own COPY replacement command, named ``\copy``, that streams the content (in either direction) with regard to files accessible to the psql client. This way, the user is able to exploit COPY without needing any particular server privilege like ``pg_write_server``.

```
\COPY
( SELECT * FROM forum.categories
WHERE pk % 2 = 1 )
TO '/tmp/categories.odd.csv'
WITH (FORMAT csv);
```



### Delimiter character as hex
`` DELIMITER E'\x3A' ``for : ASCII hex representation as well ``E'\xB'`` for vertical tab (VT) character. 

### Preprocessing file
```
sed s/~,~/\\t/g inputFile
```
## Loading using temporary table
```
/* load line to temporary table */
create temporary table t (x text);
copy t from 'foo.csv';
/* split line */
select regexp_matches(x, '^([0-9]+),(true|false),(.*)$') from t;
/* load to destination table */
insert into sent(id, is_alive, body_text)
  select x[1], x[2], x[3] 
  from (
    select regexp_matches(x, '^([0-9]+),(true|false),(.*)$') as x 
      from t) t
```
Quote strings that contain the delimiter character
If the quoted string contains the quote character, double the quote character.
Example if you want to represent two values Fred "wiggle" Smith and one, two, you'd do so as:
"Fred ""Wiggle"" Smith","one, two"