The access are allocated according to a hierarchical model : **BD --> SCHEMA --> TABLES** 

1. Grant CONNECT to the database:
````
GRANT CONNECT ON DATABASE database_name TO username;
````
2. Grant USAGE on schema:

*****Need both schema USAGE rights and object rights to perform an action on an object, like SELECT from a table.*****

if you have rights to SELECT from a table, but not the right to see it in the schema that contains it then you cannot access the table. But an object on PUBLIC schema has a default GRANT of all rights to the role public, which every user/group is a member of, so a object in PUBLIC schema does not need a extra GRANT command, unless users have been revoked from PUBLIC schema access.

````
GRANT USAGE ON SCHEMA schema_name TO username;
````
3. Grant on all tables for DML statements: SELECT, INSERT, UPDATE, DELETE:
````
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA schema_name TO username;
````
4. Grant all privileges on all tables in the schema:
````
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA schema_name TO username;
````
5. Grant all privileges on all sequences in the schema:
````
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA schema_name TO username;
````
6. Grant all privileges on the database:
````
GRANT ALL PRIVILEGES ON DATABASE database_name TO username;
GRANT all on SCHEMA ebk TO ebkadm;
````
7. Grant permission to create database:
````
ALTER USER username CREATEDB;
````
8. Make a user superuser:
````
ALTER USER myuser WITH SUPERUSER;
````
9. Remove superuser status:
````
ALTER USER username WITH NOSUPERUSER;
````
Those statements above only affect the current existing tables. To apply to newly created tables, you need to use alter default. For example:
````
ALTER DEFAULT PRIVILEGES
FOR USER username
IN SCHEMA schema_name
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO username;
````




For a production system, you can use this configuration :
```
--ACCESS DB
REVOKE CONNECT ON DATABASE nova FROM PUBLIC;
GRANT  CONNECT ON DATABASE nova  TO user;

--ACCESS SCHEMA
REVOKE ALL     ON SCHEMA public FROM PUBLIC;
GRANT  USAGE   ON SCHEMA public  TO user;

--ACCESS TABLES
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM PUBLIC ;
GRANT SELECT                         ON ALL TABLES IN SCHEMA public TO read_only ;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO read_write ;
GRANT ALL                            ON ALL TABLES IN SCHEMA public TO admin ;
```
Change owner table/sequence
```
ALTER TABLE/SEQUENCE objectname OWNER TO somerole;
```