---
tags:
  - database
  - oracle
---

# Oracle sqldeveloper hints

w sqldeveloper uruchomic zapytanie jako **Run Script (F5)**
* use Run Script (F5)
* work in SQLcli

```
 SELECT /*sql*/ * FROM EMPLOYEES;

 SELECT /*insert*/ * FROM EMPLOYEES; — Best appearance for ANSI terminal.

 SELECT /*ansiconsole*/ * FROM EMPLOYEES; — Best appearance for ANSI terminal.

SELECT /*csv*/ * FROM EMPLOYEES; — Comma-separated values

SELECT /*delimited*/ * FROM EMPLOYEES; — (Same as csv)

SELECT /*fixed*/ * FROM EMPLOYEES; — Fixed-width fields with trailing blanks

SELECT /*html*/ * FROM EMPLOYEES; — Marked-up HTML table ...
```