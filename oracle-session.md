```
SQL> SELECT b.spid, a.sid, a.serial#, a.username, a.program
     FROM v$session a, v$process b
     WHERE a.paddr = b.addr
     AND a.type = 'USER';


SELECT SID, SERIAL#, USERNAME, MACHINE, STATUS, SCHEMANAME, PROGRAM 
FROM V$SESSION
ORDER BY STATUS DESC;
```
   * SID – identyfikator sesji.
   * SERIAL# – numer seryjny sesji (potrzebny do jej zakończenia).
   * USERNAME – nazwa użytkownika.
   * MACHINE – nazwa komputera użytkownika.
   * STATUS – aktywny (ACTIVE) lub nieaktywny (INACTIVE).
   * SCHEMANAME – schemat, do którego sesja jest przypisana.
   * PROGRAM – aplikacja, która używa sesji.

Polecenie nie kończy sesji w gwaltowny sposób, lecz prosi ją o zakończenie jej samodzielnie. Bardzo często oznacza to, że sesja próbuje dokończyć bieżącą transakcję. Następnie otrzymuje status MARKEDFORKILL. Opcja IMMEDIATE przywraca kontrolę bezpośrednio do sesji. Opcja ta nie zmienia jednak sposobu zakończenia sesji.

```
ALTER SYSTEM KILL SESSION 'SID,SERIAL#' IMMEDIATE;
ALTER SYSTEM KILL SESSION '105,3215' IMMEDIATE;
```
Aby zakończyć sesję w bazie danych Real Application Clusters, konieczne jest również podanie numeru instancji. Polecenie wygląda następująco: 
```
Alter System KILL Session '<SID>,<SERIAL#>,@<N>'
```
, gdzie <N> to numer instancji.


Z poziomu systemu operacyjnego
```
SELECT spid FROM V$PROCESS WHERE addr = (SELECT paddr FROM V$SESSION WHERE SID = 105);
```
```
kill -9 <PID>
```


#### Ustawianie limitu czasu dla nieaktywnych sesji
Można ograniczyć czas bezczynności użytkowników, aby zwalniać zasoby.

1️. Ustaw limit czasu w profilu użytkownika:
```
ALTER PROFILE DEFAULT LIMIT IDLE_TIME 30; -- 30 minut bezczynności
```
2️. Sprawdź aktualne ustawienia profilu:
```
SELECT PROFILE, RESOURCE_NAME, LIMIT 
FROM DBA_PROFILES WHERE RESOURCE_NAME = 'IDLE_TIME';
```
Jeśli użytkownik przekroczy czas IDLE_TIME, jego sesja zostanie automatycznie zamknięta.

4. Monitorowanie aktywności sesji

Oracle umożliwia śledzenie aktywnych sesji oraz ich wykorzystania CPU, I/O i pamięci.

🔹 Sesje aktywne w danej chwili:

SELECT SID, SERIAL#, USERNAME, STATUS, SCHEMANAME, OSUSER, MACHINE
FROM V$SESSION
WHERE STATUS = 'ACTIVE';

🔹 Sesje zużywające najwięcej CPU:

SELECT s.SID, s.SERIAL#, s.USERNAME, t.SQL_ID, t.PHYSICAL_READS, t.CPU_TIME
FROM V$SESSION s, V$SQLAREA t
WHERE s.SQL_ID = t.SQL_ID
ORDER BY t.CPU_TIME DESC;

🔹 Sesje powodujące blokady:

SELECT blocking_session, sid, serial#, wait_class, event 
FROM V$SESSION
WHERE blocking_session IS NOT NULL;

5. Zarządzanie połączeniami użytkowników
a) Ograniczenie liczby sesji dla użytkownika

Można kontrolować, ile sesji może otworzyć pojedynczy użytkownik:

ALTER PROFILE DEFAULT LIMIT SESSIONS_PER_USER 3;

📌 Maksymalnie 3 aktywne sesje na użytkownika.
📌 Aby zobaczyć limity:

```
SELECT PROFILE, RESOURCE_NAME, LIMIT 
FROM DBA_PROFILES WHERE RESOURCE_NAME = 'SESSIONS_PER_USER';
```
b) Zamykanie wszystkich sesji użytkownika

Jeśli chcesz rozłączyć wszystkie sesje danego użytkownika:
```
BEGIN
    FOR r IN (SELECT SID, SERIAL# FROM V$SESSION WHERE USERNAME = 'NAZWA_UŻYTKOWNIKA') LOOP
        EXECUTE IMMEDIATE 'ALTER SYSTEM KILL SESSION ''' || r.SID || ',' || r.SERIAL# || ''' IMMEDIATE';
    END LOOP;
END;
```
