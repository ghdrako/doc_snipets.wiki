Pomiar dokładności za pomocą sprawdzianu krzyżowego
Dokładność nie stanowi dobrej miary wydajności modelu, zwłaszcza w przypadku wypaczonych zbiorów danych (ang. skewed datasets; sa to takie zbiory danych, w których niektóre klasy występują znacznie częściej od pozostałych.

Zdecydowanie lepszym sposobem oceny wydajności modelu jest analiza macierzy pomyłek. Ogólna koncepcja polega tu na zliczaniu przypadków zaklasyfikowania próbek z klasy A jako przykładów należących do klasy B dla wszystkich par A/B. Każdy rzad w macierzy pomyłek reprezentuje rzeczywista klasę, natomiast kolumna symbolizuje przewidywana klasę. Doskonały klasyfikator uzyskiwał by wyłącznie przykłady prawdziwie pozytywne i prawdziwie negatywne, zatem niezerowe wartości w macierzy pomyłek mieściłyby sie w głównej przekątnej(od lewego górnego do prawego dolego rogu).

Precyzja ocenia dokładność pozytywnych prognoz.
Precyzja=PP/PP+FP
Czułość=PP/PP+FN
Czesto wygodnie jest połączyć precyzje i czułość w jerden wskaźnik zwany wynikiem F1, zwłaszacza jeśli potrzebujemy jednego wskaźnika do porównania dwóch klasyfikatorów. Wynik F1 stanowi średnia harmoniczna precyzji i czułości. Wynik F1 faworyzuje klasyfikatory majace zbliżone wartości i czułości. Niestety nie możemy mieć wszystkiego na raz wraz ze wzrostem precyzji maleje czułość. To od charakteru problemu zalezy która wartość jest dla nas ważniejsza.

