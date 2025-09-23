 -------------+-------------+---------------
 author_list | 24581 | 24584
```
* 24581 is OID of regularne table
* 24584 is OID of TOAST
```
\d+ pg_toast.pg_toast_24581;
select chunk_id, chunk_seq, length(chunk_data) from pg_toast.pg_toast_24581;
```