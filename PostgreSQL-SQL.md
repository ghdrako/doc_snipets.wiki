````
--Location of specified substring [ position(substring in string) ]
select position('pan' in 'japan') As pos;
3

--Extract substring [ substring(string from [int] for [int] ]
select substring('postgres' from 3 for 3) As sub_string;
stg

--Number of characters in string [ char_length(string) ]
select char_length('Arizona') as num_chars;
7

Insert newline in SQL output
select 'line 1'||E'\n'||'line 2' As newline;
newline 
---------
 line 1 +
 line 2
(1 row)

--Dollar-quoted String constant

select $$Maria’s dogs$$ As col; --If a string contains many single quotes or backslashes then Postgres has an alternative called “dollar quoting”.
````

### search evry colum in table
````
select * from table where a ~ '...' or b ~ '...' or c ~ '...
select u from pg_user u limit 1; -- Pg has ROW datatype(s) – basically single value which contains many fields 
select u.* from pg_user u where u::text ~ '22';
````