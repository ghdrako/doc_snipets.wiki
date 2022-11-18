## Copy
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