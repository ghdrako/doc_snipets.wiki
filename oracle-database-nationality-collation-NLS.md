* https://learnsql.com/blog/collations-in-oracle/

Option Name | Description
-- | --
NLS_LANG | The current language, territory, and database character set, which are determined by session-wide globalization parameters.
NLS_LANGUAGE | The current language for the session.
NLS_SORT | The sequence of character values used when sorting or comparing text.

NLS_SORT-  we can specify the sort method (binary or linguistic) for both SQL WHERE clause operations and NLSSORT function operations.

#### check the current NLS settings
```
SELECT * FROM v$NLS_PARAMETERS;
```

Oracle provides two main types of collation: 
* binary and 
* linguistic.

#### Binary Collation

With a binary sort characters are sorted in the order of their binary representation. In case of different languages, a binary collation doesn't produce reasonable results. It’s a default collation of the database session for ORDER BY and BETWEEN (and other operations that support linguistic sort) and is set as `binary` in `NLS_COMP` variable.

#### Linguistic Collation

A linguistic sort operates by replacing characters with other binary values that reflect the character’s proper linguistic order so that a sort returns the desired result. You can specify the collation behavior by setting ``NLS_COMP = linguistic``.