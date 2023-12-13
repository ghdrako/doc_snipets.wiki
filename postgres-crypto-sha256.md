```
=> CREATE EXTENSION pgcrypto;
=> SELECT digest('blah', 'sha256');
```



Starting from PostgreSQL 11 you could use built-in functions to calculate hash value:
```
SELECT sha256('hello world!');
```