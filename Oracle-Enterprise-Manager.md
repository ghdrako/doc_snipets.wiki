---
tags:
  - database
  - oracle
---

# Oracle Enterprise Manager

```
https://<hostname>:<port>/em

```
```
SQL> SELECT DBMS_XDB_CONFIG.GETHTTPSPORT() FROM dual;
DBMS_XDB_CONFIG.GETHTTPSPORT()
------------------------------
                          5500
```
Przejrzysty podział menu na cztery pozycje: Konfiguracja, Pamięć masowa, Bezpieczeństwo i Wydajność umożliwia szybką nawigację. Pozycja menu Pamięć masowa zawiera najważniejsze funkcje służące do administrowania obszarami tabel, plikami dziennika powtórzeń i plikami kontrolnymi, natomiast pozycja Bezpieczeństwo obejmuje użytkowników, role i profile. Centrum wydajności zapewnia dobry przegląd bieżącego stanu bazy danych. Możliwe jest również identyfikowanie najważniejszych instrukcji SQL i najważniejszych sesji oraz monitorowanie długotrwałych instrukcji SQL. Zintegrowano również doradcę dostrajania SQL.