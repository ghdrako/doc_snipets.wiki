### Distinct on

DISTINCT ON ( expression [, ...] ) keeps only the first row of each set of rows where the given expressions evaluate to equal. [...] Note that the "first row" of each set is unpredictable unless ORDER BY is used to ensure that the desired row appears first. [...] The DISTINCT ON expression(s) must match the leftmost ORDER BY expression(s).

The first point is that whatever you put in the ON (), must come first in the the ORDER BY, for reasons that will hopefully shortly become clear...

```SELECT DISTINCT ON (a) a, b, c FROM a_table ORDER BY a, b```
The results are then filtered, so that for each of the distinct entities, only the first row is actually returned.