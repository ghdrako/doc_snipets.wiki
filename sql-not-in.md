```
 SELECT email
 FROM erp.customer_contact_details
 WHERE state NOT IN (SELECT state
 FROM erp.suppliers);
```

The predicate state NOT IN (SELECT state  FROM erp.suppliers) can never return TRUE if even one NULL is present. The expres
sion evaluates to “unknown” if the subquery returns any null values, effectively negating the predicate and leading to an empty result set.