* https://pgtap.org/documentation.html#canyourelate
* https://github.com/theory/pgtap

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

pg_virtualenv is a tool that creates a temporary PostgreSQL installation that will exist only while you’re running your tests.

### Regression Tests
The RegreSQL tool implements that idea. It ??nds SQL ??les in your code repos-itory and allows registering plan tests against them, and then it compares the results with what’s expected.
### Instrumentation sql
PostgreSQL implements the ``application_name`` parameter, which you can set in the connection string and with the ``SET`` command within your session. IT is then possible to have it reported in the server’s logs, and it’s also part of the system activity view ``pg_stat_activity``.
### pgTAP
```
CREATE SCHEMA IF NOT EXISTS pgTAP;
CREATE EXTENSION IF NOT EXISTS pgTAP WITH SCHEMA pgTAP;
```
1. Testing plan
The preferred way to do this is to declare a plan by calling the plan () function1.
for tests; if you only have one test, then you will call SELECT plan(1), but if you intend to implement n tests, you will declare SELECT plan(n): 
```
SET search_path TO pgTAP;
SELECT plan(1);
SELECT is_empty('select "ID" from public."ATM locations" where "ZipCode" NOT IN (select "zip" from public."Zip coordinates") Limit 1;', 'Check if there are any Bank ZipCodes not included in Zip coordinates table');
SELECT * FROM finish();
```
2.The preceding SQL code is a test to see whether there are any bank ZIP codes2.
inside the ATM locations table that are not found in the ZIP coordinates table, hence we execute that code from pgAdmin. 
3. The output shows that the test fails because the first ATM has ZipCode = 10003.
but this value cannot be found in the ZIP coordinates table; the failure is # Looks like you failed 1 test of 1.
4. Now we test the second error, because the ATM database is used to store ATM4.
locations of New York City, hence the ATM locations table must not be empty, so we have the following code for the next test:
```
SET search_path TO pgTAP;
SELECT plan(1); 
SELECT isnt_empty('select distinct "ID" FROM public."ATM locations";', 'Check if the ATM locations inside the ATM database are not empty');
SELECT * FROM finish();
```
5. We now execute the second test with pgAdmin
6. to combine the two preceding tests together into one plan. So,7.
our code will be designed for two tests with SELECT plan(2), as follows:
```
SET search_path TO pgTAP;
SELECT plan(2);
SELECT is_empty('select "ID" from public."ATM locations" where "ZipCode" NOT IN (select "zip" from public."Zip coordinates") LIMIT 1;', 'Check if there are any Bank ZipCodes not included in Zip coordinates table');
SELECT isnt_empty('select distinct "ID" FROM public."ATM locations";', 'Check if the ATM locations inside the ATM database are not empty');
SELECT * FROM finish();
```
7. Hence, when we execute the two-test plan with pgAdmin, the result will show
```
Looks like you failed 1 test of 2:
```