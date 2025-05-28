### Zarządzanie użytkownikami


#### Zmiana hasła
```
ALTER USER <nazwa_uzytkownika> IDENTIFIED BY <nowe_haslo>;
```

#### Odblokowanie użytkownika
```
ALTER USER <nazwa_uzytkownika> ACCOUNT UNLOCK;
```

#### Zablokowanie użytkownika
```
ALTER USER <nazwa_uzytkownika> ACCOUNT LOCK;
```

#### Utworzenie użytkownika
```
CREATE USER <nazwa_uzytkownika> IDENTIFIED BY <haslo>
DEFAULT TABLESPACE USERS
TEMPORARY TABLESPACE TEMP
QUOTA UNLIMITED ON USERS;
```

#### Nadawanie uprawnień
* Minimalne uprawnienie aby użytkownik mógł sie zalogować
```
GRANT CREATE SESSION TO <nazwa_uzytkownika>;
```
* Przykładowy zestaw uprawnień/rol dla programisty aby mógł tworzyć obiekty we własnym schemacie
```
GRANT CREATE SESSION TO <nazwa_uzytkownika>;
GRANT RESOURCE TO<nazwa_uzytkownika>;
GRANT CREATE VIEW, CREATE SYNONYM TO <nazwa_uzytkownika>;
```
* Przykładowy zestaw uprawnień do podglądu wszystkich tabel w bazie. Szerokie uprawnienie wiec raczej na środowiskach testowych
```
GRANT CREATE SESSION TO <nazwa_uzytkownika>;
GRANT SELECT ANY TABLE TO nowy_user;
```
* Uprawnienia dal konkretnych tabel
```
grant select on <schemat>.<tabela> to <nazwa_uzytkownika>;   -- odczyt danych z tabeli
grant select,insert,update,delete on <schemat>.<tabela> to <nazwa_uzytkownika>; -- odczyt i modyfikacja
```
```