```
create table tab(id int);
create unlogged table unlog(id int);
create temporary table temp(id int);
\dt
\timing
\timing
insert into tab values(generate_series(1,1000000));
insert into unlog values(generate_series(1,1000000));
insert into temp values(generate_series(1,1000000)); -- tylko dla sesji znika po wylogowaniu i jest przechowywana w pamieci  temp_buffers

\dt+ unlog
\dt+ temp
show temp_buffers;
```

#### Table size
```
SELECT PG_SIZE_PRETTY(
PG_TOTAL_RELATION_SIZE('schema1.tab1')
);
```

### Table cloning
#### Using Like Syntax
* not cloning  FOREIGN KEYs, triggers
* if you have a "serial" value or some other column defaulting to a sequence, it'll use the same sequence as the old table!. To fix it
`ALTER TABLE yourtable ALTER COLUMN serialcol DROP DEFAULT;` and add new
```
CREATE TABLE new_table_name (LIKE old_table_name INCLUDING ALL);
```
```
create table new (
    like old
    including defaults
    including constraints
    including indexes
);
```

cloning and add new column
```
CREATE TABLE new (like old, extra_column text);
```
#### using pg_dump
```
pg_dump -s -t old databases | sed 's/old/new/g' | psql
```

