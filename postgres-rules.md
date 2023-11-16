Rules in PostgreSQL creates additional commands to be executed
whenever any table data is modified/inserted on the table where rule
has been created. At the same time, it also can execute the code
mentioned in INSTEAD block. The majorly to create additional security
on specific table data.

```
CREATE [ OR REPLACE ] RULE name AS ON event
TO table_name [ WHERE condition ]
DO [ ALSO | INSTEAD ] { NOTHING | command | (
command ; command ... ) }
where event can be one of:
SELECT | INSERT | UPDATE | DELETE
```


To protect ADMIN entry in USER_MST rule can be created as below:
```
CREATE OR REPLACE RULE user_data_protect1 AS
ON UPDATE TO user_mst
WHERE OLD.user_name = ‘ADMIN’
DO NOTHING INSTEAD
CREATE OR REPLACE RULE user_data_protect2 AS
ON DELETE TO user_mst
WHERE OLD.user_name = ‘ADMIN’
DO NOTHING INSTEAD
```
