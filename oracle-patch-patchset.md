* CPU (Critical Patch Updates) → poprawki bezpieczeństwa, instalowane kwartalnie.
* PSU (Patch Set Updates) → poprawki błędów + CPU.
* RU (Release Updates) → pełne aktualizacje z nowymi funkcjonalnościami.
* OPatch → podstawowe narzędzie do instalacji patchy.
* Data Patch → aktualizuje zmiany w katalogu SQL po instalacji patcha.
* Backup i testy przed instalacją są obowiązkowe!


1. Sprawdzenie wersji bazy danych i aktualnego stanu patchy
```
SELECT * FROM v$version;
Oracle Database 19c Enterprise Edition Release 19.0.0.0.0 - Production
```
Sprawdzenie zainstalowanych poprawek
```
SELECT * FROM dba_registry_sqlpatch;

PATCH_ID      PATCH_DESCRIPTION               STATUS
------------  ------------------------------  ----------
33192793      Database Release Update 19.11   SUCCESS
```

Sprawdzenie statusu opatch:
```
$ORACLE_HOME/OPatch/opatch lsinventory
```

2. Pobranie odpowiedniego patcha
