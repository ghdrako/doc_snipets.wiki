```
 SELECT email
 FROM erp.customer_contact_details
 WHERE state NOT IN (SELECT state
 FROM erp.suppliers);
```

The predicate state NOT IN (SELECT state  FROM erp.suppliers) can never return TRUE if even one NULL is present. The expression evaluates to “unknown” if the subquery returns any null values, effectively negating the predicate and leading to an empty result set.
```
 SELECT email, state
 FROM erp.customer_contact_details
 WHERE state NOT IN ('Fake state')
 LIMIT 1;
 email | state
---------------------------+------
jordan.barber@example.com | NY
 (1 row)
```
 With NULLs:
```
 SELECT email, state
 FROM erp.customer_contact_details
 WHERE state NOT IN ('Fake state', null)
 LIMIT 1;
 email | state
-------+------
(0 rows)
```
 This is the same as writing NOT (state IN ('Fake state')), so basically, NOT (FALSE);
 therefore, TRUE. Adding a NULL makes the predicate unknown because NOT (state IN
 ('Fake state', null)) evaluates to NOT (NULL), which is the same as NULL, and so it
 cannot be TRUE. 