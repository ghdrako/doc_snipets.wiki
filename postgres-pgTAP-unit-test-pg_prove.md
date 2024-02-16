* https://pgtap.org/documentation.html#canyourelate

unit tests are coded in SQL too.

The relation-testing functions for implementing unit tests based on result sets. From the documentation, let’s pick a couple examples, Testing against static result sets as VALUES:
```
SELECT results_eq( 
 'SELECT * FROM active_users()', 
 $$ 
 VALUES (42, 'Anna'), 
        (19, 'Strongrrl'), 
        (39, 'Theory') 
 $$, 
 'active_users() should return active users' 
);
```
and ARRAYS:
```
SELECT results_eq( 
 'SELECT * FROM active_user_ids()', 
  ARRAY[ 2, 3, 4, 5] 
);  
```
Straight from the pg_prove command-line tool for running and harnessing pg-TAP tests, we can see how it looks:
```
1 % pg_prove -U postgres tests/ 
 tests/coltap.....ok 
 tests/hastap.....ok 
 tests/moretap....ok 
 tests/pg73.......ok 
 tests/pktap......ok 
 All tests successful.
 Files=5, Tests=216, 1 wallclock secs 9 ( 0.06 usr 0.02 sys + 0.08 cusr 0.07 csys = 0.23 CPU)
 Result: PASS You
```
### integration with ci/cd
* https://manpages.ubuntu.com/manpages/trusty/man1/pg_virtualenv.1.html
the pg_virtualenv is a tool that creates a temporary PostgreSQL installation that will exist only while you’re running your tests.