```
select * FROM pglogical.node_interface; # show node 
select * FROM pg_replication_slots; # show slots
SELECT data FROM pg_logical_slot_get_changes('repl_slot1', NULL, NULL, 'pretty-print', '1'); # show data in slot
```