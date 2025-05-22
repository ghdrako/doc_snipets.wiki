### Typy audit trail w Oracle
parametr AUDIT_TRAIL
* NONE - audyt wylaczony
* DB - Audyt do tabeli SYS.AUD$ (w bazie danych)
* DB, EXTENDED - Jak wyżej + pełny tekst zapytania i zmienne bindowane
* OS - Audyt zapisywany w plikach systemowych
* XML / XML,EXT - Audyt do pliku XML (w katalogu wskazanym przez AUDIT_FILE_DEST)

1. Ustawienie - Wymaga restartu bazy danych
```
ALTER SYSTEM SET AUDIT_TRAIL='DB, EXTENDED' SCOPE=SPFILE;
```
2. Przeniesienie tabeli AUD$ do dedykowanej przestrzeni
```
BEGIN
  DBMS_AUDIT_MGMT.set_audit_trail_location(
    audit_trail_type => DBMS_AUDIT_MGMT.AUDIT_TRAIL_DB_STD,
    audit_trail_location_value => 'AUDIT_TBS'
  );
END;
/
```
3. Włączenie audytu
```
AUDIT SESSION; --  Audyt logowania
AUDIT SELECT, INSERT, UPDATE ON hr.employees BY hr; -- Audyt operacji na konkretnej tabeli
AUDIT ALL ON hr.employees; -- Audyt wszystkich operacji na tabelach
```

#### Utrzymanie i czyszczenie audit trail
pakiet DBMS_AUDIT_MGMT
```
BEGIN
  DBMS_AUDIT_MGMT.init_cleanup(
    audit_trail_type => DBMS_AUDIT_MGMT.AUDIT_TRAIL_DB_STD,
    default_cleanup_interval => 24);
END;
/

BEGIN
  DBMS_AUDIT_MGMT.set_last_archive_timestamp(
    audit_trail_type => DBMS_AUDIT_MGMT.AUDIT_TRAIL_DB_STD,
    last_archive_time => SYSTIMESTAMP - 30);
END;
/

BEGIN
  DBMS_AUDIT_MGMT.clean_audit_trail(
    audit_trail_type => DBMS_AUDIT_MGMT.AUDIT_TRAIL_DB_STD,
    use_last_arch_timestamp => TRUE);
END;
/
```
#### Dobre praktyki:
* Twórz dedykowany tablespace tylko dla audytu.
* Regularnie archiwizuj i czyść stare wpisy z AUD$.
* Audytuj tylko to, co naprawdę istotne – audytowanie wszystkiego spowolni bazę.
* Monitoruj rozmiar tabeli `AUD$` oraz wpływ na wydajność.