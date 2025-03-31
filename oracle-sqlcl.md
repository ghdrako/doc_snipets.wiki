SQLc‌l jest dystrybuowany wraz z programem SQL Developer lub można go pobrać oddzielnie z następującej witryny:

https://www.oracle.com/database/technologies/appdev/sqlcl.html

Instalacja jest łatwa poprzez rozpakowanie pliku ZIP.

C:\Software\sqlcl\bin>sql system/manager@MITP


Domyślne formatowanie jest takie samo jak w SQL*Plus. Przyjazny dla użytkownika format można ustawić za pomocą następującego polecenia:

SQL> SET sqlformat ansiconsole

Kolejnym ulepszeniem jest historia poleceń, do której można uzyskać dostęp w dowolnym momencie za pomocą polecenia history. Po wprowadzeniu numeru polecenie może zostać wykonane ponownie.
```
history
history 10
```
