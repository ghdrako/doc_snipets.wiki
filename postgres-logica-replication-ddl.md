### replicate_ddl_command()
```
SELECT pglogical.replicate_ddl_command(
  'ALTER TABLE users ADD COLUMN last_seen_at timestamptz'
);
```
Co się działo:
* DDL wykonywał się lokalnie
* pglogical wysyłał tekst polecenia
* subscriber wykonywał ten sam DDL