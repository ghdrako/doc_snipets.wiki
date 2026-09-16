---
tags:
  - database
  - nosql
  - programming
  - python
---

# Python sqlite

* https://remusao.github.io/posts/few-tips-sqlite-perf.html

```
import sqlite3
with con = sqlite3.connect("database.sqlite"):
  # do your operations here
  pass
```


```
import sqlite3
mydb = sqlite3.connect('demo.db')
mycr = mydb.cursor()
mycr.execute('create table login(UNAME text, UPASS text)')
mydb.commit()
mycr.execute("insert into login values(...)")
mydb.close()
```
### Use sqlite as dbm
* https://docs.python.org/3.13/library/dbm.html#module-dbm.sqlite3