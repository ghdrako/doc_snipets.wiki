W przypadku wykrywania spamu mamy do czynienia z klasyfikatorem binarnym czyli algorytmu przewidującego przynależność obiektu do jednej z dwóch klas.



Pomiar dokładności za pomocą sprawdzianu krzyżowego
Dokładność nie stanowi dobrej miary wydajności modelu, zwłaszcza w przypadku wypaczonych zbiorów danych (ang. skewed datasets; sa to takie zbiory danych, w których niektóre klasy występują znacznie częściej od pozostałych.

Zdecydowanie lepszym sposobem oceny wydajności modelu jest analiza macierzy pomyłek (ang. confusion matrix). Ogólna koncepcja polega tu na zliczaniu przypadków zaklasyfikowania próbek z klasy A jako przykładów należących do klasy B dla wszystkich par A/B. Każdy rzad w macierzy pomyłek reprezentuje rzeczywista klasę, natomiast kolumna symbolizuje przewidywana klasę. Doskonały klasyfikator uzyskiwał by wyłącznie przykłady prawdziwie pozytywne i prawdziwie negatywne, zatem niezerowe wartości w macierzy pomyłek mieściłyby się w głównej przekątnej(od lewego górnego do prawego dolnego rogu).

Precyzja ocenia dokładność pozytywnych prognoz.
```
Precyzja=PP/PP+FP
Czułość=PP/PP+FN
```
Często wygodnie jest połączyć precyzje i czułość w jeden wskaźnik zwany wynikiem F1, zwłaszcza jeśli potrzebujemy jednego wskaźnika do porównania dwóch klasyfikatorów. Wynik F1 stanowi średnia harmoniczna precyzji i czułości. Wynik F1 faworyzuje klasyfikatory mające zbliżone wartości i czułości. Niestety nie możemy mieć wszystkiego na raz wraz ze wzrostem precyzji maleje czułość. To od charakteru problemu zależny która wartość jest dla nas ważniejsza.

Wykres krzywej charakterystyki roboczej odbiornika (ang. receiver operating characteristic - ROC) stanowi kolejne popularne narzędzie wraz z klasyfikatorami binarnymi.

