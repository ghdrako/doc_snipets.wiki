---
tags:
  - database
  - postgres
---

# Postgres ddl table

* Rename table 
```
ALTER TABLE suppliers RENAME TO product_suppliers;
```
* Change the data type of the column 
  * https://notso.boringsql.com/posts/how-not-to-change-postgresql-column-type/
  * https://brandur.org/postgres-default
```
ALTER TABLE products  ALTER COLUMN discount_percentage SET DATA TYPE integer;
```
An alter native way to change the data type of a column in PostgreSQL is by utilizing the ``USING`` clause within the ``ALTER TABLE`` statement. This clause allows you to specify a conversion expression for more complex type transformations.
```
ALTER TABLE sales   ALTER COLUMN order_date TYPE DATE  USING order_date::date;
```

``order_date::date`` is the conversion expression applied to each i example text value in the order_date column to cast it into the desired date format. This method is particularly useful for handling more intricate data type conversions.



* add column

* add column with default
  * https://brandur.org/postgres-default
Before Postgres 11 requires a full rewrite of the table and all its indexes. Because there’s now a non-null value involved, the database ensures data integrity by going back and injecting it into every existing row.

In bigger installations where it becomes a problem. Rewriting a table with a large body of existing data will take about as long as you’d expect, and in the meantime, the rewrite will take an [ACCESS EXCLUSIVE lock](https://www.postgresql.org/docs/current/static/explicit-locking.html) on the table. ACCESS EXCLUSIVE is the coarsest granularity of table lock possible, and it’ll block every other operation until it’s released; even simple SELECT statements have to wait. In any system with a lot of ongoing access to the table, that’s a huge problem.

Because it’s not possible to cheaply add a DEFAULT column, it’s also not possible to add a column set to NOT NULL. By definition non-null columns need to have values for every row, and you can’t add one to a non-empty table without specifying what values the existing data should have, and that takes DEFAULT.

The change adds two new fields to [pg_attribute](https://www.postgresql.org/docs/current/static/catalog-pg-attribute.html), a system table that tracks information on every column in the database:

  * atthasmissing: Set to true when there are missing default values.
  * attmissingval: Contains the missing value.

As scans are returning rows, they check these new fields and return missing values where appropriate. New rows inserted into the table pick up the default values as they’re created so that there’s no need to check atthasmissing when returning their contents.

The pg_attribute fields are only used as long as they have to be. If at any point the table is rewritten, Postgres takes the opportunity to insert the default value for every row and unset atthasmissing and attmissingval.

Due to the relative simplicity of attmissingval, this optimization only works for default values and function calls that are non-volatile [1](https://brandur.org/postgres-default#footnote-1). Using it with a volatile function like random() won’t set atthasmissing and adding the default will have to rewrite the table like it did before. Non-volatile function calls work fine though. For example, adding DEFAULT now() will put the transaction’s current value of now() into atthasmissing and all existing rows will inherit it, but any newly inserted rows will get a current value of now() as you’d expect.
* drop column
```
ALTER TABLE product_suppliers  DROP COLUMN address;
```
* Add a unique constraint
```
ALTER TABLE products  ADD CONSTRAINT unique_product_name UNIQUE (product_name);
```
* rename column
```
ALTER TABLE transakcje_zaksiegowane 
RENAME COLUMN ins_sys_ts TO ins_sys_ts_skasuj;
```
Efektem jest zmiana metadanych (nazwy) istniejącej kolumny a nie usuniecie i dodanie nowej.Jesli ta kolumna byla w widoku widok nie jest invalidowany tylko sa Automatycznie aktualizowane zależne definicje widoków w katalogu systemowym.
Jesli widok logicznie wczesniej mial
```
tza.ins_sys_ts AS ins_sys_ts,
```
to po operacji rename Postgres przepisał to wewnętrznie na:
```
tza.ins_sys_ts_skasuj AS ins_sys_ts,
```
czyli widok nadal działał, tylko już na starej kolumnie pod nową nazwą.

### Alter table only
W PostgreSQL słowo kluczowe ONLY w poleceniu ALTER TABLE służy do ograniczenia działania modyfikacji wyłącznie do wskazanej tabeli, bez wpływu na jej tabele potomne w hierarchii dziedziczenia.​
#### Znaczenie `ALTER TABLE ONLY`

Domyślnie, jeśli tabela posiada tabele potomne (np. w przypadku dziedziczenia), polecenie ALTER TABLE zastosuje zmiany zarówno do tabeli nadrzędnej, jak i wszystkich jej potomków. Dodanie słowa `ONLY` przed nazwą tabeli powoduje, że zmiana dotyczy tylko tej konkretnej tabeli, bez propagowania do tabel potomnych.​

Przykład:
```
ALTER TABLE ONLY orders DROP CONSTRAINT chkamount;
```
To polecenie usunie ograniczenie chkamount tylko z tabeli orders, pozostawiając je nienaruszone w ewentualnych tabelach potomnych.​

Kiedy używać `ONLY`?
* Gdy chcesz zmodyfikować strukturę wyłącznie jednej tabeli, nie wpływając na jej potomków.​
* Podczas usuwania lub dodawania ograniczeń, które nie powinny być dziedziczone przez tabele potomne.​
* W sytuacjach, gdy zależy Ci na precyzyjnej kontroli nad zakresem modyfikacji w strukturze bazy danych.​

Użycie `ONLY` zapewnia większą kontrolę nad modyfikacjami w bazie danych, szczególnie w strukturach z dziedziczeniem tabel.