```
alter table <table_name> add column <field_name> TIMESTAMP NOT NULL IMPLICITLY HIDDEN FOR EACH ROW ON UPDATE AS ROW CHANGE TIMESTAMP;
```

Pole aktualizowane przez wewnetrzne mechanizmy db2 przy aktualizacji rekordu. ''HIDDEN'' powoduje ze w ``select *`` sie nie pokazuje