---
tags:
  - database
  - oracle
---

# Oracle upgrade

Upgrade method
* Assistent für das Datenbank-Upgrade (DBUA‌)
* Upgrade mit dem Oracle Enterprise Manager
* Manuelles Upgrade
* Export-/Import-Verfahren
* Transportable Tablespace oder Transportable Database
* Logische Standby-Datenbank einsetzen
* Oracle Golden Gate verwenden
* Storage-Split/Mirror-Verfahren

Aby zminimalizować ryzyko zmiany planów wykonania instrukcji SQL, parametr ``optimizer_features_enabled`` można najpierw ustawić na wersję źródłowej bazy danych.



Dzięki funkcjonalności Real Application Testing ‌możliwe jest zweryfikowanie zachowania bazy danych po aktualizacji przed faktycznym aktualizacją.