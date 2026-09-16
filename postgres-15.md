---
tags:
  - database
  - postgres
---

# Postgres 15

* https://www.postgresql.org/docs/15/release-15.html
* https://www.pgrs.net/2023/11/14/two-exciting-postgresql-features-to-improve-null-handling/

* Octobre 2022 ‑ Novembre 2027
*  Performances :
  * DISTINCT parallelise 
  * pg_dump & sauvegardes, recovery, partitionnement – Changements
  * przyspieszenie odzyskiwania po przywróceniu restartu

Dwie zmiany ważnego zachowania: 
* wzmocnienie bezpieczeństwa, schemat publiczny nie jest już domyślnie zapisywalny dla wszystkich użytkowników; 
*  fizyczna kopia zapasowa w trybie wyłącznym nie jest już dostępna.

#### [ Partial foreign key updates in referential integrity triggers](https://www.postgresql.org/message-id/flat/CACqFVBZQyMYJV%3DnjbSMxf%2BrbDHpx%3DW%3DB7AEaMKn8dWn9OZJY7w%40mail.gmail.com)

```
support partial foreign key updates in referential integrity triggers!

This is useful for schemas that use a denormalized tenant id across multiple tables, as might be common in a multi-tenant application:

    CREATE TABLE tenants (id serial PRIMARY KEY);
    CREATE TABLE users (
      tenant_id int REFERENCES tenants ON DELETE CASCADE,
      id serial,
      PRIMARY KEY (tenant_id, id),
    );
    CREATE TABLE posts (
        tenant_id int REFERENCES tenants ON DELETE CASCADE,
        id serial,
        author_id int,
        PRIMARY KEY (tenant_id, id),
        FOREIGN KEY (tenant_id, author_id)
          REFERENCES users ON DELETE SET NULL
    );

This schema has a problem. When you delete a user, it will try to set both the tenant_id and author_id columns on the posts table to NULL:

    INSERT INTO tenants VALUES (1);
    INSERT INTO users VALUES (1, 101);
    INSERT INTO posts VALUES (1, 201, 101);
    DELETE FROM users WHERE id = 101;
    ERROR:  null value in column "tenant_id" violates not-null constraint
    DETAIL:  Failing row contains (null, 201, null).

When we delete a user, we really only want to clear the author_id column in the posts table, and we want to leave the tenant_id column untouched. The feature I added is a small syntax extension to support doing exactly this. You can provide an explicit column list to the ON DELETE SET NULL / ON DELETE SET DEFAULT actions:

    CREATE TABLE posts (
        tenant_id int REFERENCES tenants ON DELETE CASCADE,
        id serial,
        author_id int,
        PRIMARY KEY (tenant_id, id),
        FOREIGN KEY (tenant_id, author_id)
          -- Clear only author_id, not tenant_id
          REFERENCES users ON DELETE SET NULL (author_id)
          --                                  ^^^^^^^^^^^
    );

I initially encountered this problem while converting a database to use composite primary keys in preparation for migrating to Citus [2], and it required adding custom triggers for every single foreign key we created. Now it can be handled entirely by Postgres!
```

#### Logical replication improvements
* https://www.postgresql.fastware.com/blog/postgresql-15-and-beyond#log-repl
Row filtering and column filtering were added to logical replication, both with server-side compression.

#### MERGE(https://www.postgresql.org/docs/15/sql-merge.html)
* https://www.postgresql.org/docs/15/transaction-iso.html#XACT-READ-COMMITTED - wyszukac MERGE


The MERGE operation it's replacing is something like "SELECT, followed by UPDATE/INSERT".Implicit  in that sequence is transmitting the selected rows over the network,  and buffering the rows in-memory on the client side.With MERGE, you eliminate the network stress, and push the burden of managing the rows in-memory onto the postgres server.That's quite nice if you have beefy operations and want to keep the services/jobs running those operations lean. 
You can do them individually yes, but you can’t do INSERT and UPDATE from the same SELECT CTE.Before, you’d have to either load the data in the client side or duplicate the CTE across two statements in a transaction.


You can, like this:
```
    WITH results as (
      SELECT ...
    ),

    inserted_rows AS (
      INSERT ...
      SELECT * FROM results
      ...
    ),

    deleted_rows AS (
      DELETE ...
      USING results
      ... 
    )

    UPDATE ...
    FROM results
```





#### security invoker views
* https://pganalyze.com/blog/5mins-postgres-row-level-security-bypassrls-security-invoker-views-leakproof-functions
* https://www.mydbops.com/blog/security-invoker-views-in-postgresql-15/
```
CREATE VIEW viewname with(security_invoker=true) AS SELECT query;
```

#### Sort improvments
* https://techcommunity.microsoft.com/t5/azure-database-for-postgresql/speeding-up-sort-performance-in-postgres-15/ba-p/3396953

#### Adding CSV and JSON log format
https://www.postgresql.org/docs/15/runtime-config-logging.html

#### Parralel distinct
* https://git.postgresql.org/gitweb/?p=postgresql.git;a=commitdiff;h=22c4e88ebff408acd52e212543a77158bde59e69
* https://git.postgresql.org/gitweb/?p=postgresql.git;a=blob;f=src/backend/optimizer/plan/planner.c;h=468105d91ea71dc195aae1ed12ab3a2044128ca2;hb=refs/heads/REL_15_STABLE#l4420