---
tags:
  - database
  - postgres
---

# Postgres internal development

* https://git.postgresql.org/ - Głównym repozytorium PostgreSQ
* https://www.openhub.net/p/postgres/analyses/latest/ - aktywnosc

Na początku 2023 roku PostgreSQL składał się z 1.6 miliona linii kodu, z czego jedną czwartą stanowiły komentarze.
Ten wskaźnik pokazuje, że kod jest bardzo dobrze udokumentowany i opatrzony komentarzami. Dzięki temu tekst jest łatwy do odczytania i tym samym wygodny do debugowania. I proporcje te nie zmieniają się na przestrzeni lat. Kod jest w większości napisany w języku C, przez około 200 aktywnych programistów, którzy w ciągu ostatnich kilku lat dokonywali około 200 zatwierdzeń miesięcznie.

### Wersje
* https://www.postgresql.org/ftp/source/ 

* Last Version (10+) 
  * X : major version (10, 11, … 16) 
  * X.Y : minor version (14.8, 15.3) 
* Before version 10 (outdated !) 
   * X.Y : major version (8.4, 9.6) 
   * X.Y.Z : minor version (9.6.24)

* https://www.postgresql.org/about/featurematrix