```
SET LINESIZE 150
COL FILE_NAME FORMAT A35
SELECT file_name, autoextensible AUTO,
         (increment_by * (SELECT VALUE
                            FROM v$parameter
                           WHERE UPPER (NAME) = 'DB_BLOCK_SIZE'))
       / 1024
       / 1024 przyrost_mb,
       ROUND (BYTES / 1024 / 1024 / 1024) gb,
       ROUND (maxbytes / 1024 / 1024 / 1024) maxgb,
       ROUND ((maxbytes - BYTES) / 1024 / 1024 / 1024) wolne_gb
  FROM dba_data_files
 WHERE tablespace_name = 'SYSAUX';
select
      extract( day from snap_interval) *24*60+
      extract( hour from snap_interval) *60+
      extract( minute from snap_interval ) "Snapshot Interval min",
      extract( day from retention) *24*60+
      extract( hour from retention) *60+
      extract( minute from retention ) "Retention Interval min",
      (extract( day from retention) *24*60+
      extract( hour from retention) *60+
      extract( minute from retention ))/60/24 "Ret Interv days"
from dba_hist_wr_control;
```

#### oceny, czy SYSAUX może się jeszcze rozrastać, czy już doszło do limitu
```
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