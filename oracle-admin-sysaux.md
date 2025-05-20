* https://oracledbwr.com/purging-cleaning-sysaux-tablespace-in-oracle/

#### Sprawdzenie czy SYSAUX może się jeszcze rozrastać, czy już doszło do limitu
```
SET LINESIZE 150
COL FILE_NAME FORMAT A35
SELECT file_name, autoextensible AUTO,
       (increment_by * (SELECT VALUE
                        FROM v$parameter
                        WHERE UPPER (NAME) = 'DB_BLOCK_SIZE')) / 1024 / 1024 przyrost_mb, -- jaki jest przyrost rozmiaru przy AUTOEXTEND
       ROUND (BYTES / 1024 / 1024 / 1024) gb,                    -- aktualny rozmiar
       ROUND (maxbytes / 1024 / 1024 / 1024) maxgb,              -- maksymalny rozmiar jaki plik moze osiagnac
       ROUND ((maxbytes - BYTES) / 1024 / 1024 / 1024) wolne_gb  -- Ile jeszcze plik może urosnąć w GB
  FROM dba_data_files
 WHERE tablespace_name = 'SYSAUX';
```

#### Sprawdź co zajmuje miejsce w sysaux
```
SELECT occupant_name,occupant_desc, space_usage_kbytes/1024 AS MB_USED
FROM v$sysaux_occupants
ORDER BY MB_USED DESC;
```

* SM/ADVISOR - Dane z SQL Tuning Advisor, Segment Advisor itd.
* SM/OPTSTAT - Historyczne dane statystyk zbieranych przez DBMS_STATS

##### Czyszczenie SM/ADVISOR (Segment Advisor, SQL Advisor)
```
BEGIN
  FOR r IN (SELECT task_name FROM dba_advisor_tasks WHERE owner = 'SYS')
  LOOP
    DBMS_ADVISOR.DELETE_TASK(task_name => r.task_name);
  END LOOP;
END;
/
```

##### usunąć stare dane SM/OPTSTAT (historia statystyk)
```
EXEC DBMS_STATS.PURGE_STATS(SYSDATE - 7);  --  Usunąć dane starsze niż 7 dni
EXEC DBMS_STATS.ALTER_STATS_HISTORY_RETENTION(7); --  Zmienić czas trzymania historii
```