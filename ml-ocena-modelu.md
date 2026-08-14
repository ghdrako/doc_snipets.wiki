#### Podział danych
Strategie podziału  na dane uczace/testowe:
* wydzielenie (ang. holdout) 
* k-krotny sprawdzian krzyżowy (ang. k-fold cross-validation)
* metoda samowsportna (ang. bootstrap method)

W metodzie wydzielania zestaw danych losowych jest dzielony na dwie czesci: zbiór uczacy i zbiór testowy wedlug zadanej proporcji np 80/20.
W metodzie k-krotny sprawdzian krzyżowy dane sa rozdzielone na k zbiorów o mniej wiecej równym rozmiarze. Uczonych jest k modeli, a każdy z nich oceniany jest za pomocą poszczególnych zbiorów. W każdej iteracji jeden zbiór bedzie przechowywany do testowania a, a pozostalych k-1 zbiorów jest używanych zbiorczo do uczenia modelu.
 
<img width="420" height="191" alt="obraz" src="https://github.com/user-attachments/assets/3ac2af8f-ebe0-407d-9979-c4c804069356" />
 
Metoda samowsportna jest metodą przepróbkowujaca (ang oversampling). Przeprowadza iteracyjnie losowanie danych ze zwracaniem zupelnie przypadkowo. Nalezy podac rozmiar próby i ilosc iteracji.

<img width="377" height="206" alt="obraz" src="https://github.com/user-attachments/assets/182c8556-1144-4658-8610-da4885963c83" />


### Ocena modelu

W przypadku wykrywania spamu mamy do czynienia z klasyfikatorem binarnym czyli algorytmu przewidującego przynależność obiektu do jednej z dwóch klas.



Pomiar dokładności za pomocą sprawdzianu krzyżowego
Dokładność nie stanowi dobrej miary wydajności modelu, zwłaszcza w przypadku wypaczonych zbiorów danych (ang. skewed datasets; sa to takie zbiory danych, w których niektóre klasy występują znacznie częściej od pozostałych.

Zdecydowanie lepszym sposobem oceny wydajności modelu jest analiza macierzy pomyłek (ang. confusion matrix). Ogólna koncepcja polega tu na zliczaniu przypadków zaklasyfikowania próbek z klasy A jako przykładów należących do klasy B dla wszystkich par A/B. Każdy rzad w macierzy pomyłek reprezentuje rzeczywista klasę, natomiast kolumna symbolizuje przewidywana klasę. Doskonały klasyfikator uzyskiwał by wyłącznie przykłady prawdziwie pozytywne i prawdziwie negatywne, zatem niezerowe wartości w macierzy pomyłek mieściłyby się w głównej przekątnej(od lewego górnego do prawego dolnego rogu).

<img width="338" height="237" alt="obraz" src="https://github.com/user-attachments/assets/4e7e08b7-c474-4f4e-9249-0ced35a04632" />


Błąd możemy interpretować jako iloraz sumy wszystkich fałszywych przewidywań przez sumę wszystkich prognoz:
 
<img width="261" height="60" alt="obraz" src="https://github.com/user-attachments/assets/af787f95-7493-4821-95ef-fd7bd99b8922" />

Dokładnośc predykcji mozna wyliczyć bezpośrednio z błedu
<img width="257" height="52" alt="obraz" src="https://github.com/user-attachments/assets/61feab10-1045-4cf5-a845-b18d7c2d8b65" />



Odsetek prawdziwie pozytywnych (OPP ang. true positive rate) i odsetek fałszywie pozytywnych (OFP ang. false positive rate) to metryki skuteczności użyteczne zwłaszcza w przypadku niezrównoważonych klas:
<img width="207" height="96" alt="obraz" src="https://github.com/user-attachments/assets/872c92f5-3552-4b9f-8bc8-f49c25fbf6d3" />



Precyzja (PRE; ang. precision)  ocenia dokładność pozytywnych prognoz.
```
Precyzja=PP/PP+FP
Czułość=PP/PP+FN  - inaczej pełność (PEŁ; ang. recall)
```
<img width="202" height="87" alt="obraz" src="https://github.com/user-attachments/assets/d2423295-bd46-48f7-95c4-b6aef658ee2c" />




W praktyce często wygodnie jest połączyć precyzje i czułość w jeden wskaźnik zwany wynikiem F1, zwłaszcza jeśli potrzebujemy jednego wskaźnika do porównania dwóch klasyfikatorów. Wynik F1 stanowi średnia harmoniczna precyzji i czułości. Wynik F1 faworyzuje klasyfikatory mające zbliżone wartości i czułości. Niestety nie możemy mieć wszystkiego na raz wraz ze wzrostem precyzji maleje czułość. To od charakteru problemu zależny która wartość jest dla nas ważniejsza.

<img width="194" height="57" alt="obraz" src="https://github.com/user-attachments/assets/d415c10c-32c7-4ab1-b242-0beba35ce1d1" />


Wykresy krzywej charakterystyki roboczej odbiornika (ang. receiver operating characteristic - ROC) sa bardzo dobrymi narzędziami doboru modelu klasyfikacyjnego, bazujacymi na jego skuteczności obliczonej na podstawie odsetka fauszywie pozytywnych i prawdziwie pozytywnych które wyliczamy przez przesuniecie progu decyzjnego klasyfikatora. 

Na osi pionowej (Y) przedstawia czułość (TPR), a na osi poziomej (X) odsetek fałszywie pozytywnych wyników (FPR, czyli 1 minus swoistość) dla każdego możliwego progu decyzji.

Linia przerywana na wykresie symbolizuje krzywą ROC całkowicie losowego klasyfikatora; dobry klasyfikatorstara dąży do lewej górnej częsci wykresu.

Jednym ze sposobów porównania klasyfikatorów jest pomiar ich obszaru pod krzywą (ang. area under the curve - AUC). Obszar AUC w przypadku doskonałego klasyfikatora byłby równy 1, natomiast w całkowicie losowym klasyfikatorze ma on wartość 0,5.,

Krzywa ROC to krzywa wykreślona w kwadracie jednostkowym łącząca punkty o współrzędnych wyznaczonych przez [czułość i swoistość](https://pl.wikipedia.org/wiki/Czu%C5%82o%C5%9B%C4%87_i_swoisto%C5%9B%C4%87) dla różnych poziomów odcięcia. Wykreślając krzywą ROC, na osi x przedstawia się „1 minus swoistość”, czyli frakcję wyników fałszywie pozytywnych wśród wszystkich obiektów w rzeczywistości negatywnych (ang. false positive rate), zaś na osi y – czułość, czyli frakcję wyników wskazanych jako pozytywne wśród wszystkich obiektów rzeczywiście należących do klasy pozytywnej (ang. true positive rate).

