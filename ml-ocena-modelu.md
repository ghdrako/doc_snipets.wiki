W przypadku wykrywania spamu mamy do czynienia z klasyfikatorem binarnym czyli algorytmu przewidującego przynależność obiektu do jednej z dwóch klas.



Pomiar dokładności za pomocą sprawdzianu krzyżowego
Dokładność nie stanowi dobrej miary wydajności modelu, zwłaszcza w przypadku wypaczonych zbiorów danych (ang. skewed datasets; sa to takie zbiory danych, w których niektóre klasy występują znacznie częściej od pozostałych.

Zdecydowanie lepszym sposobem oceny wydajności modelu jest analiza macierzy pomyłek (ang. confusion matrix). Ogólna koncepcja polega tu na zliczaniu przypadków zaklasyfikowania próbek z klasy A jako przykładów należących do klasy B dla wszystkich par A/B. Każdy rzad w macierzy pomyłek reprezentuje rzeczywista klasę, natomiast kolumna symbolizuje przewidywana klasę. Doskonały klasyfikator uzyskiwał by wyłącznie przykłady prawdziwie pozytywne i prawdziwie negatywne, zatem niezerowe wartości w macierzy pomyłek mieściłyby się w głównej przekątnej(od lewego górnego do prawego dolnego rogu).

<img width="338" height="237" alt="obraz" src="https://github.com/user-attachments/assets/4e7e08b7-c474-4f4e-9249-0ced35a04632" />



Precyzja ocenia dokładność pozytywnych prognoz.
```
Precyzja=PP/PP+FP
Czułość=PP/PP+FN
```
Często wygodnie jest połączyć precyzje i czułość w jeden wskaźnik zwany wynikiem F1, zwłaszcza jeśli potrzebujemy jednego wskaźnika do porównania dwóch klasyfikatorów. Wynik F1 stanowi średnia harmoniczna precyzji i czułości. Wynik F1 faworyzuje klasyfikatory mające zbliżone wartości i czułości. Niestety nie możemy mieć wszystkiego na raz wraz ze wzrostem precyzji maleje czułość. To od charakteru problemu zależny która wartość jest dla nas ważniejsza.

Wykres krzywej charakterystyki roboczej odbiornika (ang. receiver operating characteristic - ROC) stanowi kolejne popularne narzędzie wraz z klasyfikatorami binarnymi.

Na osi pionowej (Y) przedstawia czułość (TPR), a na osi poziomej (X) odsetek fałszywie pozytywnych wyników (FPR, czyli 1 minus swoistość) dla każdego możliwego progu decyzji.

Linia przerywana na wykresie symbolizuje krzywą ROC całkowicie losowego klasyfikatora; dobry klasyfikatorstara dąży do lewej górnej częsci wykresu.

Jednym ze sposobów porównania klasyfikatorów jest pomiar ich obszaru pod krzywą (ang. area under the curve - AUC). Obszar AUC w przypadku doskonałego klasyfikatora byłby równy 1, natomiast w całkowicie losowym klasyfikatorze ma on wartość 0,5.,

Krzywa ROC to krzywa wykreślona w kwadracie jednostkowym łącząca punkty o współrzędnych wyznaczonych przez [czułość i swoistość](https://pl.wikipedia.org/wiki/Czu%C5%82o%C5%9B%C4%87_i_swoisto%C5%9B%C4%87) dla różnych poziomów odcięcia. Wykreślając krzywą ROC, na osi x przedstawia się „1 minus swoistość”, czyli frakcję wyników fałszywie pozytywnych wśród wszystkich obiektów w rzeczywistości negatywnych (ang. false positive rate), zaś na osi y – czułość, czyli frakcję wyników wskazanych jako pozytywne wśród wszystkich obiektów rzeczywiście należących do klasy pozytywnej (ang. true positive rate).

