## Wstęp
    IaC - kod tworzy infrastrukturę
      Zalety w porównaniu z manualna konfiguracja:
         standaryzacja
         kod wersjonowany w systemie kontroli wersji
         możne byc zintegrowany w procesie CI/CD
         szybsza zmiana i wdrażanie środowisk
         
    Język deklaratywny imperatywny
        W bash można napisać skrypt ale sami musimy zarządzać stanem. 
        W imperatywnym definiujemy stan do którego należny doprowadzić.


## Język HCL
    Wstęp – język deklaratywny vs imperatywne
    Bloki
    Typy zmiennych
    Interpolacja
    Podstawowe komendy

## Rodzaje bloków
    Providers
    Provisioners
    Resources
    Plik .tfstate


Ustalanie zależności pomiędzy zasobami (depends)
Outputs

## Zmienne
    Lokalne
    Plik variables.tf
    Plik .tfvars

​## Wybrane wbudowane funkcje
    Join, split
    Element, Length
    Replace
    File, pathexpand

## Logika
    If używając count
    Pętle – for, for-each

## Zagadnienia zaawansowane
    Moduły
    Workspace
    Ustawianie wersji wtyczek (plugin)
    Szablony
    Zdalna synchronizacja pliku tfstate poprzez AWS S3



​