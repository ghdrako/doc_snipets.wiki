---
tags:
  - perl
  - scripting
---

# Perl CPAN

* Konfiguracja CPAN
```
perl -MCPAN -e shell
```
* https://metacpan.org/ - strona do wyszukiwania pakietow

* CPAN jako interfejs polecen
```
cpan
>find module
>install Nazwa::Modulu
```
* CPAN jako lina kommend
```
cpan -l | grep Nazwa
cpan Nazwa::Modulu
cpan LWP::Simple
```
* sprawdzenie czy modul jest zainstalowany
```
perl -MJSON -e "print 'JSON module is installed';"
```
* wylistowanie zainstalowanych pakietow
```
perl -MExtUtils::Installed -e 'print join("\n", ExtUtils::Installed->new()->modules), "\n";'
```
```
autobundle #  Polecenie stworzy plik z listą zainstalowanych modułów w katalogu ~/.cpan/Bundle/
```
* sprawdzenie werski konkretnego modulu
```
perl -MModul::Nazwa -e 'print $Modul::Nazwa::VERSION, "\n";'
```