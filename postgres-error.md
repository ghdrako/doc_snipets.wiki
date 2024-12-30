##### 53200 Out of Memory
* https://doc.rockdata.net/errors/out_of_memory/
```
SHOW work_mem;
SHOW max_connections;
select * from pg_settings where name='work_mem';
```