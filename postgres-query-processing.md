---
tags:
  - database
  - postgres
---

# Postgres query processing

* https://internals-for-interns.com/series/the-sql-query-roadtrip/
* https://www.highgo.ca/2024/01/26/a-comprehensive-overview-of-postgresql-query-processing-stages/

Stages:
* [Parse](https://internals-for-interns.com/posts/postgresql-sql-parsing/)
* Analyze
* [Rewrite](https://internals-for-interns.com/posts/postgres-query-rewriting/)
* [Plan](https://www.highgo.ca/2024/03/22/understand-postgresqls-planner-simple-scan-paths-vs-plans/)
  * https://internals-for-interns.com/posts/postgres-query-planner/
* [Execute](https://www.highgo.ca/2024/05/17/understand-postgersqls-portal-executor-vs-process-utility/)
  * https://internals-for-interns.com/posts/postgres-executor/
