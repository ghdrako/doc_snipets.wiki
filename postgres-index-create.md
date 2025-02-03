Tunning
```
SET maintenance_work_mem = '40GB'; -- zwiekszenie pamięć dostępną do budowy indeksów, co przyspieszy operację i pozwoli uniknąć problemów z pamięcią.
SET work_mem = '1GB'; -- więcej pamięci na operacje sortowania
```
#### Monitoring 
```
SELECT * FROM pg_stat_progress_create_index;
```