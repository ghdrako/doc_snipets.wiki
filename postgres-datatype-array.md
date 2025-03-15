### Array type
* https://www.postgresql.org/docs/devel/arrays.html
* https://www.w3resource.com/PostgreSQL/postgresql-array-operators-and-functions.php

PostgreSQL has built-in support for arrays with ability to process array elements from SQL directly. This capability includes indexing facilities thanks to GIN indexing.

Arrays can be used to denormalize data and avoid lookup tables. A good rule of thumb for using them that way is that you mostly use the array as a whole, even if you might at times search for elements in the array. Heavier processing is going to be more complex than a lookup table.

#### Creating

A classic example of a good use case for PostgreSQL arrays is user-defined tags.
```
create table hashtag 
 ( 
 id bigint primary key, 
 date timestamptz, 
 uname text, 
 message text, 
 location point, 
 hashtags text[] 
 );

```
#### Inserting
* [Using ARRAY constructor](https://www.postgresql.org/docs/current/sql-expressions.html#SQL-SYNTAX-ARRAY-CONSTRUCTORS)
```
INSERT INTO students (id, name, age, home_coordinates) VALUES (1, 'John', 15, ARRAY[40.7, 74.0]);
```
* Directly inserting values
```
INSERT INTO students (id, name, age, home_coordinates) VALUES (1, 'John', 15, {40.7, 74.0});
```





```
regexp_matches(message, '(#[^ ,]+)', 'g') as match
```
* ``regexp_matches()`` with the `g` flag to return every match found and not just the first tag in a message. Those multiple matches are returned one per rów. 
```
array_agg(match[1] order by match[1]) as hashtags
```


* ``unnest()`` function  allows processing the array’s content as if it were just another relation.
```
select tag, count(*) 
 from hashtag, unnest(hashtags) as t(tag) 
 group by tag 
 order by count desc 
 limit 10;
```
```
create index on hashtag using gin (hashtags);
```
Gin index access method allows PostgreSQL to index the contents of the arrays, the tags them-selves, rather than each array as an opaque value. Replacement for array is lookup table if array Will be inefficient. 

####  Using in pg/plsql
```
DECLARE  my_array INTEGER[];
```
You can initialize an array with values using curly braces:
```
DECLARE  my_array INTEGER[] := '{1, 2, 3}';
```
You can access individual elements of an array using square brackets. 
The following is a simple example:
```
postgres=# DO  
$$  
DECLARE  
  my_array INTEGER[] := '{1, 2, 3}';
  second_element INTEGER;
BEGIN
  second_element := my_array[2];
  RAISE NOTICE 'second element from my array is: %', second_element;
END;
$$;
```