https://www.postgresql.org/docs/current/functions-event-triggers.html
* https://github.com/striim/doc-downloads/blob/main/pg_ddl_setup_410.sql

```
CREATE EVENT TRIGGER pg_get_ddl_command on ddl_command_end EXECUTE PROCEDURE ddl_capture_command();
CREATE EVENT TRIGGER pg_get_ddl_drop on sql_drop EXECUTE PROCEDURE ddl_capture_command();
```