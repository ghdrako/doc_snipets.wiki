 
##  IaC - kod tworzy infrastrukturę i odzwierciedla ja
      Zalety w porównaniu z manualna konfiguracja:
         standaryzacja
         kod wersjonowany w systemie kontroli wersji
         możne byc zintegrowany w procesie CI/CD
         szybsza zmiana i wdrażanie środowisk
         
##  Język deklaratywny imperatywny
       Jak zamienić kod w infrastrukturę.
        W bash można napisać skrypt ale sami musimy zarządzać stanem. 
        W imperatywnym definiujemy stan do którego należny doprowadzić. Nie definiujemy co utworzyć co skasować a co zmienić
        Indepotentnosc
##  GitOps - git jako jedyne źródło prawdy 
       Cały stan systemów jest przechowywane w repozytorium. Dzięki temu mamy wersjonowane wszystkie elementy kluczowe do poprawnego funkcjonowania 
       systemów. Zyskujemy wiedzę na temat historii zmian, kto ich dokonał i dlaczego.

## Terraform
       .tf - pliki konfiguracyjne
       terraform - narzędzie linii komend
       [providers](https://mktg-content-api-hashicorp.vercel.app/api/assets?product=terraform&version=refs%2Fheads%2Fstable-website&asset=website%2Fimg%2Fdocs%2Fintro-terraform-apis.png)



## Język HCL - Hashicorp Configuration Language
    Wstęp – język deklaratywny vs imperatywne
    Bloki
    Typy zmiennych
    Interpolacja
    Podstawowe komendy

Terraform supports two types of plugins:

• Providers 
    
     A provider is responsible for understanding API interactions and exposing resources. Providers generally are an IaaS (e.g. AWS, GCP, Microsoft Azure,  OpenStack), PaaS (e.g. Heroku), or SaaS services (e.g. Terraform Cloud, DNSimple, CloudFlare).

• Provisioner 
 
     Provisioners are used to execute scripts on a local or remote machine as part of resource creation or destruction. Provisioners can be used to bootstrap a resource, cleanup before destroy, run configuration management, etc.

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