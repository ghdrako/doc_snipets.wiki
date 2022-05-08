## Wstep
    IaC - kod tworzy infrastrukture
      Zalety w porownaniu z manualna konfiguracja:
         standaryzacja
         kod wersjonowany w systemie kontroli wersji
         moze byc zintegrowany w procesie CI/CD
         szybsza zmiana i wdrazanie srodowisk
         
    Język deklaratywny imperatywny
        W bash mozna napisac skrypt ale sami musimy zarzadzac stanem. W imperatywnym definjujemy stan do ktorego nalezy doprowadzic.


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