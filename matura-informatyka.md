* https://kandydaci.usz.edu.pl/kursy-maturalne/
* https://navoica.pl/
* https://strefawiedzypfr.pl/

### Informatyka
* https://matematykaszkolna.pl/strona/3548.html
* https://www.korepetycjezinformatyki.pl/pewniaki-maturalne-informatyka/
* https://www.korepetycjezinformatyki.pl/baza-wiedzy/
* https://binarnie.pl/maturazinformatyki/
#### Materiały
* https://github.com/wernexnrs/MATURA-INFORMATYKA - dobre
* https://github.com/sszczep/Niezbednik-Maturzysty-Informatyka/tree/master/_notes/algorytmy
* https://github.com/JakubSamulski/algorytmy_matura?tab=readme-ov-file
* https://github.com/informacja/Matura
#### Arkusze
* https://github.com/bartekpacia/matura - rozwiazania
* https://github.com/igorjoz/matura - rozwiazania
* https://github.com/Chr1skyy/Matura-Informatyka - rozwiazania
* https://github.com/breftejk/Matura-Informatyka - rozwiazania
* https://github.com/NimVrod/Matura_Odp 
* https://kursmaturainformatyka.pl/pl/blog/jak_wyglada_matura_z_informatyki_2023
* https://arkusze.pl/informatyka-matura-poziom-rozszerzony/
* https://cke.gov.pl/egzamin-maturalny/egzamin-w-starej-formule/arkusze/
* https://cke.gov.pl/images/_EGZAMIN_MATURALNY_OD_2023/Informatory/Informator_EM2023_informatyka.pdf
* https://cke.gov.pl/images/_EGZAMIN_MATURALNY_OD_2015/Materialy/Zbiory_zadan/Matura_Zbi%C3%B3r_zada%C5%84_Informatyka.pdf
* https://binarnie.pl/microsfot-excel-a-matura-informatyki/
* https://www.iws.edu.pl/ark/a_art

#### Teoria
* https://www.korepetycjezinformatyki.pl/teoria-z-informatyki/

#### Access i SQL
* https://www.youtube.com/watch?v=7A2RQfU6ptY&list=PLKmH7u1gA9hpm3ZqWhsn2XvGAeX3b9SM0 - kurs
* https://www.korepetycjezinformatyki.pl/microsoft-access-przydatne-narzedzie-na-maturze-z-informatyki/
* https://www.korepetycjezinformatyki.pl/nie-zdefiniowana-funkcja-maksimum-w-wyrazeniu-jak-sobie-z-tym-poradzic/
* https://www.korepetycjezinformatyki.pl/rozwiazania-matura-z-informatyki-maj-2021/
* https://www.korepetycjezinformatyki.pl/matura-z-informatyki-2021-zmiany-w-podstawie-programowej/
* https://www.w3schools.com/sql/trysql.asp?filename=trysql_asc
#### Excel
* https://www.youtube.com/watch?v=cu3hCP27vMg&list=PLpEP9TjZ__-Fz_WgMlHaQTyfx2DzQcEeo
* https://www.youtube.com/watch?v=DLeFmbbfvoI  - licz.jezeli licz.warunki
* https://www.youtube.com/playlist?list=PLKmH7u1gA9hr0U59uCEDhr_G2Yn2yV0M5 kurs excel do matury
* https://www.korepetycjezinformatyki.pl/arkusz-kalkulacyjny/
* https://www.korepetycjezinformatyki.pl/wykresy-w-excelu-tego-spodziewaj-sie-tez-na-maturze-z-informatyki/
* https://www.korepetycjezinformatyki.pl/tabele-przestawne-w-excelu/
* https://www.korepetycjezinformatyki.pl/zadania-z-excela-na-maturze-jak-sie-za-nie-zabrac/

#### Python
* https://www.korepetycjezinformatyki.pl/matura-z-informatyki-dlaczego-python-jest-najlepszym-wyborem/
* https://www.korepetycjezinformatyki.pl/przydatne-funkcje-w-jezyku-python/
* https://www.korepetycjezinformatyki.pl/python/
* https://github.com/abixadamj/matura-inf-2019-rozszerzona
* https://www.youtube.com/watch?v=lg4Ttk10OcA - odczyt pliku
* https://www.youtube.com/watch?v=d2d1-qNsYZY&list=PLOYHgt8dIdoyhR1aXfcpVJvD_csTj5AFf - dane w roznych systemach liczbowych z plikow
#### C++
* https://github.com/Rytchet/matura2018



## 1. Programowanie: Żelazne Szablony i Narzędzia
```
def solve():
    input_path = "dane.txt"          # Zmień na dane_przyklad.txt podczas weryfikacji
    output_path = "wyniki.txt"

    with open(input_path, "r", encoding="utf-8") as fin:
        # Wczytanie z oczyszczeniem białych znaków
        lines = [line.strip() for line in fin if line.strip()]

    # Przykład: rozbicie na liczby całkowite
    # numbers = [int(line) for line in lines]

    # Przykład: wiersze zawierające pary wartości
    # data = [line.split() for line in lines]

    with open(output_path, "w", encoding="utf-8") as fout:
        # Formatowanie odpowiedzi pod wymogi CKE
        fout.write("Zadanie 1:\n")
        fout.write(f"Wynik: {42}\n")

if __name__ == "__main__":
    solve()
```
1.2. Gotowce Algorytmiczne (Koniecznie do wykucia)



## 2. Bazy Danych (SQL / MS Access / Base)
### 2.1. Złota procedura importu (Zero błędów)

    Ogląd surowego pliku: Zanim klikniesz „Importuj”, otwórz plik w Notatniku. Sprawdź:

        Separator kolumn: tabulacja, średnik czy przecinek?

        Separator dziesiętny: kropka czy przecinek?

        Pierwszy wiersz: czy zawiera nazwy pól?

    Kluczowa zasada typów danych:

        Wszelkie identyfikatory, kody pocztowe, telefony i numery PESEL ustawiaj jako Krótki tekst (Text/Varchar). Zaimportowanie ich jako Liczba utnie wiodące zera (np. PESEL 03... zamieni się w 3...).

        Daty: zweryfikuj format (RRRR-MM-DD vs DD.MM.RRRR).

    Relacje: Zawsze twórz relacje w widoku relacji przed tworzeniem kwerend. Włącz opcję Wymuszaj więzy spójności (Referential Integrity). Jeśli Access zgłasza błąd spójności – w danych występuje rekord potomny bez rodzica (sprawdź typy kluczy).

### 2.2. Żelazny zestaw konstrukcji SQL
A. Wyszukiwanie braków (Elementy, które nie wystąpiły w relacji)

Scenariusz: Znajdź klientów, którzy nie złożyli żadnego zamówienia.
```
SELECT Klienci.IdKlienta, Klienci.Nazwisko
FROM Klienci
LEFT JOIN Zamowienia ON Klienci.IdKlienta = Zamowienia.IdKlienta
WHERE Zamowienia.IdZamowienia IS NULL;
```
Filtrowanie agregatów (WHERE vs HAVING)

Scenariusz: Znajdź działy, w których średnia pensja pracowników zatrudnionych po 2020 roku przekracza 5000 zł.

```SQL
SELECT Dzial, AVG(Pensja) AS SredniaPensja
FROM Pracownicy
WHERE RokZatrudnienia > 2020       -- Warunek na pojedyncze wiersze PRZED grupowaniem
GROUP BY Dzial
HAVING AVG(Pensja) > 5000;         -- Warunek na WYNIK agregacji PO grupowaniu
```
Wartości skrajne z remisami (Top N with ties)

Scenariusz: Wypisz 3 najlepiej zarabiających uczniów wraz z ewentualnymi remisami.

W MS Access:
```SQL
    SELECT TOP 3 WITH TIES Imie, Nazwisko, Punkty
    FROM Uczniowie
    ORDER BY Punkty DESC;
```

W czystym SQL (podzapytanie uniwersalne):
```SQL

    SELECT Imie, Nazwisko, Punkty
    FROM Uczniowie
    WHERE Punkty >= (
        SELECT MIN(Punkty) 
        FROM (SELECT DISTINCT TOP 3 Punkty FROM Uczniowie ORDER BY Punkty DESC)
    )
    ORDER BY Punkty DESC;
```
## 3. Arkusz Kalkulacyjny (MS Excel / Calc)
### 3.1. Formuły, które trzeba znać na pamięć

Formuła | Zastosowanie | Składnia / Przykład
-- | -- | --
X.WYSZUKAJ | Nowoczesne złączenie tabel (zastępuje WYSZUKAJ.PIONOWO) | =X.WYSZUKAJ(szukana_wartosc; tablica_szukana; tablica_zwracana; "brak")
INDEKS + PODAJ.POZYCJĘ | Uniwersalne złączenie (działa w każdym arkuszu, szuka też w lewo) | =INDEKS(B$2:B$1000; PODAJ.POZYCJĘ(E2; A$2:A$1000; 0))
LICZ.WARUNKI | Zliczanie elementów spełniających wiele kryteriów | =LICZ.WARUNKI(A$2:A$1000; ">10"; B$2:B$1000; "K")
SUMA.WARUNKÓW | Sumowanie warunkowe | =SUMA.WARUNKÓW(C$2:C$1000; A$2:A$1000; ">10"; B$2:B$1000; "K")
ZAOKR.DO.TEKST / Format | Kontrola precyzji zapisu (miejsca po przecinku) | Ustawienie formatu komórki 0,00 lub formuła =ZAOKR(A1; 2)

### 3.2. Triki przyspieszające pracę
* Blokowanie komórek (F4): Jeden klik klawisza F4 wstawia dolary $A$1 (blokada wiersza i kolumny). Dwa kliknięcia – $A1, trzy – A$1. Przy przeciąganiu formuł po tysiącach wierszy brak blokady zakresu to błąd numer jeden.
* Podwójne kliknięcie w uchwyt autouzupełniania: Zamiast przeciągać kursor myszy przez 50 000 wierszy, kliknij dwukrotnie w mały czarny kwadracik w prawym dolnym rogu aktywnej komórki. Arkusz natychmiast uzupełni kolumnę do końca sąsiednich danych.
* Tabela przestawna jako weryfikator: Każdą kwerendę SQL lub zadanie agregujące w arkuszu zweryfikujesz w 15 sekund Tabelą Przestawną (Pivot Table). Wrzucasz pole grupujące do Wierszy, a pole sumowane do Wartości.
