PKI
https://github.com/piona/stacjait-pki
#### Podstawowe usługi ochrony informacji (security service)
* integralność(integrity) - informacja nie została zmieniona
* uwierzytelnienie(authentication) - wiemy z kim rozmawiamy - dowód osobisty
* niezaprzeczalnosc(non-repudation) - brak mozliwosci wyparcia sie operacji
* poufność(confidentality) - zabezpieczenie danych przed nieuprawnionym odczytem

Inne uslugi powiazane z bezpieczenstwem:autoryzacja(authorization) - sprawdzenie czy ma dostep do zasobow, dostepnosc (avaliability),rozliczalnosc(accoutablility),anonimowosc(anonymity),autentycznosc(autenticity),niezawodnosc(relability)

wiarygodny system (dependable system)

#### Integralnosc 
np uszkodzi sie dysk - trzeba miec backup

Alice Bob, Malory(podsluchuje)

algorytmy funkcji skrotu - funkcje haszujaca
kryptograficzna funkcja skrotu odporna na kolizji 

#### Uwierzytelnienie
* Cechy imię,nazwisko,pesel i udowodnienie ze sa takie za które się podaje - proces weryfikacji tożsamości - poprzez proces identyfikacji. Identyfikacja z twarzy lub odciska palca. Potrzebny d
* podpisy cyfrowe
* hasla
* kody uwiezytalniojace

#### Niezaprzeczalnosc
* Zaufana strona trzecia (notariusz)
* podpis cyfrowy
* znacznik czasowy
* usluga kosztowna bo trzeba zaplacic stronie trzeciej

#### Poufność
* list pakujemy w kopertę 
* algorytmy szyfrujące

A----------------------->B
  |                 |
  |                 |
  E                 M

Bezpieczny kanal do wymiany klucza. Klucz byl krotszy niz informacja.

w symetrycznych wszystkie klucze sa prawidlowe
w asymetrycznych nie wszystkie



/dev/random  - zbierane dane ze srodowiska - dobra entropia - ja czesto klikamy, 


Tryby
ECB - kazdy blok


algorytm DH
problem logarytmu dyskretnego

#### Funkcje skrutu
sha1 zlaman, uzywac sha2 sha256
sha3

integralnosc ale brak uwiezytelnienia - nie wiemy kto wygenerowal skrót

kody uwiezytalniajace wiadomos - uzaleznienie skrotu od jakiegos klucza - ktory wymienimy DiffiHellmanem

zlozonosc funkcji skrotu to polowa ikosci bitow np sha256 sila 128


#### Uwiezytelnienie
uwiezytelnie silne - pod spodem kryptografie
uwiezytelnienie wieloskladnikowe - nie oznacza silne haslo i sms, glos + lokalizacja


Atak na kod blik - chca wyciagnac kod blik 