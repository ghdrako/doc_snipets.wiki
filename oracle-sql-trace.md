SQL Trace to narzędzie diagnostyczne w Oracle Database, które umożliwia śledzenie wykonania zapytań SQL na poziomie sesji. Działa poprzez rejestrowanie szczegółowych informacji o wykonaniu zapytań, takich jak:
* Czas wykonania zapytań.
* Ilość operacji wejścia/wyjścia (I/O).
* Liczba przeczytanych, zapisanych i zmodyfikowanych bloków.
* Wykorzystanie pamięci PGA/SGA.
* Sposób wykonania zapytań (czy używa indeksów, czy pełnego skanowania tabel).

Pliki śledzenia SQL Trace można później analizować przy użyciu narzędzia TKPROF lub innych metod.

### Włączenie SQL Trace dla sesji
#### Włączenie SQL Trace dla bieżącej sesji
```
ALTER SESSION SET sql_trace = TRUE;
...
ALTER SESSION SET sql_trace = FALSE;
```

#### Włączenie SQL Trace dla innej sesji (DBA)
```
SELECT sid, serial#, username, program
FROM v$session
WHERE username = 'HR';
```
```
EXEC DBMS_SYSTEM.SET_SQL_TRACE_IN_SESSION(123, 456, TRUE);
...
EXEC DBMS_SYSTEM.SET_SQL_TRACE_IN_SESSION(123, 456, FALSE);
```

#### Włączenie SQL Trace dla całej bazy danych (uważnie!)
```
ALTER SYSTEM SET sql_trace = TRUE;

ALTER SYSTEM SET sql_trace = FALSE;
```

### Lokalizacja plikow SQL Trace
```
SHOW PARAMETER user_dump_dest;
```

Przykładowa ścieżka do pliku:
```
/u01/app/oracle/diag/rdbms/orcl/trace/orcl_ora_12345.trc
```

### Analiza wyników SQL Trace za pomocą TKPROF

#### Przetworzenie pliku .trc za pomocą TKPROF

W terminalu lub SQL*Plus wykonujemy:
```
tkprof orcl_ora_12345.trc output_file.txt sort=execpu
```
Opcja `sort=execpu` oznacza, że wyniki zostaną posortowane według użycia CPU.
