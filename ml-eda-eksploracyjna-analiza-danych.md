eda

Eksploracyjna analiza danych jest wykorzystywana na każdym etapie cyklu życia danych, od sprawdzenia jakości danych, przez przygotowanie do formalnego modelowania, az do potwierdzenia ze model jest sensowny. W eksploracyjnej analizie danych wchodzimy w proces odkrywania, nieustanie zadając pytania. Używamy wykresów aby odkryć cechy danych, zbadać rozkłady wartości i ujawnić relacje, których nie można ujawnić podczas prostych podsumowań numerycznych. Ta eksploracja obejmuje przekształcanie, wizualizacje i podsumowanie danych w celu budowania i potwierdzenia naszej interpretacji, identyfikowania i rozwiązywania potencjalnych problemów z danymi oraz informowania o późniejszych analizach.

Eksploatacyjna analiza danych możne dostarczać cennych spostrzeżeń, ale trzeba zachować ostrożność w odniesieniu do wyciąganych wniosków. Ważna jest świadomość, że eksploatacyjna analiza danych możne wpłynąć obciążenie systematyczne analizy.Eksploatacyjna analiza danych to proces przesiewania i podejmowania decyzji, który możne mieć wpływ powtarzalność późniejszych wyników opartych na modelu.

Dobra praktyką jest raportowanie i dostarczanie kodu z eksploracyjnej analizy danych, aby inni byli świadomi dokonanych wyborów i obranych ścieżek podczas uczenia się o tych danych.

Na poczatek nalezy określić typ cech jakie maja dane. Rozrózniamy nominalne,porzadkowe,ilościowe. Typ cech nie jest tym samym, co typ przechowywania danych. 

Transformacja cech jakościowych:
* zmiana etykiety kategorii np w celu oszczedzenia miejsca
* zwijanie kategorii  np aby zmniejszyc ich liczbę
* konwersja cech ilośćiowej na porzadkową 

Typy cech prowadza nas podczas analizy. Pomagaja one określić operacje, wizualizacje i modele, które możemy w znaczacy sposób zastosować do danych. 
typ cechy | Wymiar | Wykres,
---------- | ------ | ---------
Ilosciowa | Jedna cecha | Rug plot, histogram, krzywa gęstości, wykres pudełkowy, wykres skrzypcowy
Jakościowa | Jedna cecha | Wykres słupkowy,dot plot(wykres punktowy jednej cechy), wykres liniowy,wykres kołowy
Ilośiowa | Dwie cechy | WYkres punktowy, krzywa gładka, wykres konturowy, mapa cieplna, wykres kwantylowo-kwantylowy
Jakościowa | Dwie cechy | WYkresy kolumnowe grupowane, wykresy mozajkowe, nakładajace sie linie
Mieszana | Dwie cechy | Nakładajaca sie krzywa gestości  , grupowane wykresy pudełkowe, nakładajace sie krzywe gładkie ,wykres kwantylowo-kwantylowy


 