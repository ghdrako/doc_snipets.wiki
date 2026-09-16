---
tags:
  - database
  - postgres
---

# Postgres architecture

* https://public.dalibo.com/exports/formation/manuels/formations/dba2/dba2.handout.html
<img width="897" height="557" alt="obraz" src="https://github.com/user-attachments/assets/efdd20c1-5387-40f1-ad3a-63d183faf150" />

Architektura PostgreSQL jest wieloprocesowa, a nie wielowątkowa.Oznacza to, że każdy proces PostgreSQL jest wykonywany w odizolowanym kontekście pamięci, a komunikacja między tymi procesami opiera się na mechanizmach układu międzyprocesowego: semaforach, obszarach pamięci współdzielonej, gniazdach. Kontrastuje to z architekturą wielowątkową, w której cały silnik działa w jednym procesie, z wieloma wątkami egzekucyjnymi (kontekstami), gdzie wszystko jest domyślnie współdzielone.

Główną zaletą tej architektury wieloprocesowej jest stabilność: jeden proces, w przypadku problemu, uszkadza tylko pamięć (lub pamięć współdzieloną), awaria jednego procesu nie wpływa bezpośrednio na innych. Jego główną wadą jest statyczna alokacja zasobów pamięci współdzielonej: nie są one do wielkości gorącej wielkości.

Wszystkie procesy PostgreSQL uzyskują dostęp do obszaru „wspólnej pamięci”. Obszar ten zawiera informacje, które należy udostępnić między klientami, takie jak pamięć podręczna danych, na przykład informacje o stanie każdej sesji.

PostgreSQL korzysta z architektury klienta i serwera. Połączymy się tylko z PostgreSQL za pomocą dobrze zdefiniowanego protokołu, nigdy nie uzyskujemy dostępu do plików danych.
```
# ps f -e --format=pid,command | grep -E "postgres|postmaster"
```
W Ubuntu głowny proces nie nazywa sie postmaster tylko postgres.

* **postmaster** -  jest odpowiedzialny za nadzorowanie innych procesów, a także biorąc pod uwagę połączenia przychodzące.
* **background writer** and **checkpointer** - realizuja zapisy w tle
* **walwriter** - pisze z wyprzedzeniem do dziennika transakcji, w celu ograniczenia pracy operacji COMMIT.
* **autovacuum launcher** - zarzadza wykonywaniem operacji autovacuum

![obraz](https://github.com/user-attachments/assets/99351b81-b143-4141-a5b5-4577d1141f04)



Cluster > Catalog > Schema > Table > Columns & Rows

So in both Postgres and the SQL Standard we have this containment hierarchy:

* A computer may have one cluster or multiple.
* A database server is a cluster.
* A cluster has [catalogs](https://en.wikipedia.org/wiki/Database_catalog). ( Catalog = Database )
* Catalogs have [schemas](http://www.postgresql.org/docs/current/static/ddl-schemas.html). (Schema = [namespace](https://en.wikipedia.org/wiki/Namespace) of tables, and security boundary)
* Schemas have [tables](https://en.wikipedia.org/wiki/Table_(database)).
* Tables have [rows](https://en.wikipedia.org/wiki/Row_(database)).
* Rows have values, defined by [columns](https://en.wikipedia.org/wiki/Column_(database)).
    Those values are the business data your apps and users care about such as person's name, invoice due date, product price, gamer’s high score. The column defines the [data type](https://en.wikipedia.org/wiki/Data_type) of the values (text, date, number, and so on).

Diagram showing nesting boxes representing how connecting on a port gets you to cluster (a database server) which contains one or more Catalogs (a database) each of which contains one or more Schemas (a namespace) each of which contains tables each of which has rows.

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/d89e7480-12a4-454e-803f-64c5a0079901)

#### PostgreSQL Process Architecture
* https://medium.com/@hnasr/postgresql-process-architecture-f21e16459907

![obraz](https://github.com/user-attachments/assets/b5d684f6-40ea-4a99-9851-d27ffb47c1a7)

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/50a78f94-12a7-4b3c-bdd5-0c946f925437)

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/0c8d5a37-c1bc-4629-9c41-86fc95f5410b)

![obraz](https://github.com/user-attachments/assets/b7610ca4-c3b2-49ce-8290-d8e79a347b23)

![obraz](https://github.com/user-attachments/assets/a712cda3-4eb5-4467-9452-e1ed8ea447c5)

All the database background tasks are performed by the PostgreSQL 
Postmaster process.
The PostgreSQL server background tasks are: security and access 
manager, transaction processing manager, locking manager, query 
processing manager, I/O storage manager, write ahead log (WAL) manager, 
vacuum, and free space manager.

![obraz](https://github.com/user-attachments/assets/e14c18ae-7e60-481f-9e7b-444431585053)
![obraz](https://github.com/user-attachments/assets/cfed6edb-554b-4bac-86fa-13b1477dc7f9)

The database table data resides in the data directory, in default and 
non-default locations. For non-default tablespace, a symbolic link is 
created, which is used during creation of the tablespace.


#### Postmaster proces function
![obraz](https://github.com/user-attachments/assets/b2e82c36-518c-4c5b-80c6-d0b8df11cb2e)

#### Proces functions
![obraz](https://github.com/user-attachments/assets/2afc9e72-72cc-40d4-ba87-1d906a9e52b1)

#### Spawn new proces - conection client - by postmaster - not need separate listener as in oracle
![obraz](https://github.com/user-attachments/assets/cc1715f3-82b8-4db6-85b4-6a7526835859)


### Postgres directory architecture
1. base/ — katalog z bazami danych 
  * Każda baza danych przechowywana jest w osobnym podfolderze 
  * Nazwa podfolderu to OID (ObjectIdentifier) bazy danych 
  * W środku — pliki tabel i indeksów 
  * Każdy plik ma nazwę równą OID tabeli
2. pg_wal/ — logi WAL (dziennik zapisu wstępnego) 
  * Write-Ahead Log — dziennik, do którego zapisywane są wszystkie zmiany zanim zostaną zastosowane do danych 
  * Pliki mają nazwy w formacie 000000010000000000000001 
  * W przypadku awarii systemu PostgreSQL używa WAL do odzyskiwania danych 
  * Rozmiar WAL kontrolowany jest przez parametr `max_wal_size`
3. pg_log/ — logi błędów i zdarzeń 
  * Zawiera pliki logów: postgresql-YYYY-MM-DD_HHMMSS.log 
  * Można ustawić rotację logów przez parametry `log_rotation_age`, `log_rotation_size` 
  * Przydatne do diagnozowania problemów