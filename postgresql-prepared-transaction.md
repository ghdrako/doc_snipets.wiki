You can find all prepared transactions and their xmin value with the following query:
```
SELECT gid, prepared, owner, database, transaction AS xmin
FROM pg_prepared_xacts
ORDER BY age(transaction) DESC;
```
Once identified, you can either use the [ROLLBACK PREPARED](https://www.rockdata.net/docs/14/sql-rollback-prepared.html) SQL statement to remove the prepared transactions, or use the [COMMIT PREPARED](https://www.rockdata.net/docs/14/sql-commit-prepared.html) SQL statement to commit the prepared transactions, just as following:
```
COMMIT PREPARED <gid_from_above>;
ROLLBACK PREPARED <gid_from_above>;
```