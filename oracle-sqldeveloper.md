---
tags:
  - database
  - oracle
---

# Oracle sqldeveloper

#### Wlaczenie numerowania lini w edytorze
* Otwórz ustawienia: Narzędzia (Tools) → Preferencje (Preferences)
* Przejdź do edytora kodu: Code Editor → Line Gutter
* Zaznacz opcję: Show Line Numbers (Pokaż numery linii)

#### Dozyskanie hasel
* https://abskmj.github.io/sqldev-pw-decryptor/

* connections.xml - encrypted password
  * C:\Users\<USER>\AppData\Roaming\SQL Developer\
  * C:\Users\<user_name>\AppData\Roaming\"SQL Developer"\system18.1.0.095.1630\o.jdeveloper.db.connection
* product-preferences.xml - (db.system.id)
  * C:\Users\<user_name>\AppData\Roaming\"SQL Developer"\system18.1.0.095.1630\o.sqldeveloper\



#### Porownanie planow wykonaia
* F10 - wyswietl plan
* czerwona szpilka - pin
* F10 - nowy plan po zmianie zapytania do porownania

#### Rozwijznie * do listy kolumn
```
select * from x; -- najedz na gwiazdke i rozwin
```
#### Filter in grid

menu kontekstowe na nagøowku (columns - jakie ukryc kolumny, sort jak sortowac) Przy kazdym naglowku kolumny jest lejek do zawezania wartosci.
Ctrl+F - Wyszukiwanie w gridzie


#### Import data
menu kontekstowe na **tabeli** - import data. Wizard dla generacji pliku ctl sla sqldeveloper, External table or inserts na podstawie pliku tekstowego.
                                          Jesli plik xls to wizard dla Excela


#### Skroty

* ctrl + click -  na zaznaczonej nazwie obiektu przechodzi do opisu (Open Database Objects)
* alt + g      -  wyszukiwanie obiektu po zaznaczonej nazwie   
* shift + f4   -  describe object PL/SQL

Database->Worksheet->Show query results in new tabs

#### Sql Developer Hints
```
select /*csv*/ * from scott.tmp;
select /*insert*/ * from scott.tmp;
/*csv*/
/*xml*/
/*html*/
/*delimited*/
/*insert*/
/*loader*/
/*fixed*/
/*text*/
/*jason*/   od 4.1

lub 
SET SQLFORMAT csv -- (od 4.1)
SET SQLFORMAT     -- powrot do defaulta

!!!Aby widzielc efekt F5 run script !!!!!

SELECT /*csv*/ * FROM scott.emp;
SELECT /*xml*/ * FROM scott.emp;
SELECT /*html*/ * FROM scott.emp;
SELECT /*delimited*/ * FROM scott.emp;
SELECT /*insert*/ * FROM scott.emp;
SELECT /*loader*/ * FROM scott.emp;
SELECT /*fixed*/ * FROM scott.emp;
SELECT /*text*/ * FROM scott.emp;

```
#### run SqlDeveloper in Debug mode

``sqldeveloper.config`` change last line to read 'debug.conf' vs 'non-debug.conf' 
log in logging panel

#### import data from xls to table

* prawy klawisz na tablicy opcja import data...
* wybrac plik xls i przejsc kreatora

#### Przenoszenie danych Data Pump przy uzyciu SqlDevelopera

data pump wizards are accessible from DBA browser (View > DBA)
+ add new connection and expand connection node 

#### Utworzenie nowego okna gdy w poprzednim wykonuje dlugie zapytanie
* Ctrl-Shift-N
* nowe okno podpiete bedzie pod ta samej instancji
* The combination works from the main/orginal worksheet

#### Accessing SQL History

* Ctrl+Down - Next
* Ctrl-Up   - Previous


#### pomiar czasu operacji
```
set timing on
```
view->task progress pokazuje kroki z planu wykonania zapytania wraz z postepem 

#### SQL-Developer: How to prevent the “Java Heap Space” error
* Close all open SQL-Developer instances.
* Find the “sqldeveloper.conf” file. Windows: goto the directory where the SQL-Developer program is installed. ... C:\Tools\sqldeveloper\sqldeveloper\bin
* Open the file “sqldeveloper.conf” with the text editor of your choise.
* Add a new line with the following text to the file: AddVMOption -Xmx1024M.
* Save the file.
