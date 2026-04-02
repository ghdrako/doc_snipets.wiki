Cursors can be used for row-by-row processing, although that is an inefficient use of cursors within PostgreSQL and should be avoided in favor of using SQL to perform set operations. However, in addition to row-by-row processing, cursors are a mechanism of memory management within PostgreSQL. When you have very large data sets, you can avoid memory bottlenecks by using a cursor to process smaller batches of rows. A very common way to use this is in combination with a function. 

```
DO $$ 
DECLARE  
  counter int; 
  filmcrew CURSOR FOR SELECT person_id, job FROM film_crew; 
  rec record; 
BEGIN 
  OPEN filmcrew; 
  counter = 0;
  WHILE counter < 2 LOOP 
    FETCH NEXT FROM filmcrew INTO rec; 
    counter = counter + 1; 
    RAISE NOTICE 'Job: %', rec.job; 
 END LOOP; 
END; $$ 
```

```
CREATE OR REPLACE FUNCTION film_crew_info() 
RETURNS TABLE (personname TEXT, title TEXT, 
               department TEXT, job TEXT) 
AS $$ 
BEGIN  
RETURN QUERY 
   SELECT 
 p.name AS personname, 
 f.title, 
 fc.department, 
 fc.job 
   FROM 
 film_crew AS fc   JOIN person AS p ON 
 fc.person_id = p.person_id 
   JOIN film AS f ON 
 fc.film_id = f.film_id; 
END  
$$ LANGUAGE plpgsql;

BEGIN; 
DECLARE 
  filmcrew CURSOR FOR  SELECT * FROM film_crew_info(); 
  FETCH 15 
  FROM 
  filmcrew; 
COMMIT; 
```
This will pull 15 rows in a batch out of the cursor.

Cursors within PostgreSQL and PL/pgSQL have some utility but are infrequently used. 