---
tags:
  - ogolne
---

# Ml ocena modelu ewaluacja modelu

#### Podział danych
Strategie podziału  na dane uczace/testowe:
* wydzielenie (ang. holdout) 
* k-krotny sprawdzian krzyżowy (ang. k-fold cross-validation)
* metoda samowsportna (ang. bootstrap method)

W metodzie wydzielania zestaw danych losowych jest dzielony na dwie części: zbiór uczący i zbiór testowy według zadanej proporcji np 80/20. Trenujemy model za pomocą zbioru uczącego a następnie weryfikacja za pomocą zbioru testowego. Takie podejście ma jednak dwie słabe strony. Po pierwsze, wydajność działania modelu możne być w dużej mierze zależna, od tego które obserwacje zostały wybrane do umieszczenia w zbiorze uczącym. Po drugie model nie został wytrenowany z użyciem wszystkich danych ani nie będzie oceniany z ich wykorzystaniem. Znacznie lepsza strategia, przezwyciężająca te słabości, nosi nazwę k-krotnego sprawdzianu krzyżowego.  

<img width="388" height="152" alt="obraz" src="https://github.com/user-attachments/assets/85deb6b2-e20e-42e8-8e1b-ba91ad97a937" />


W metodzie k-krotny sprawdzian krzyżowy dane są rozdzielone na k zbiorów o mniej więcej równym rozmiarze zwane podzbiorami.Model jest trenowany za pomocą k-1 podzbiorów połączonych w jeden zbiór uczący, zaś ostatni jest używany w charakterze zbioru testowego. Ta operacja zostaje powtórzona k razy, przy czym za każdym razem jako zbiór testowy wykorzystywany jest inny podzbiór. Kolejnym krokiem jest uśrednienie wydajności działania modelu dla wszystkich k iteracji, aby w ten sposób otrzymać ostateczny wynik.
Podczas stosowania tej metody trzeba wziaść pod uwagę trzy ważne kwestie. Po pierwsze przyjęto założenie ze każda obserwacja została utworzona niezależnie od innych tzn dane sa niezależnie identycznie rozłożone (ang independent identical distribution IDD). Jeśli dane nie są IDD dobrze jest je wymieszać podczas przepisywania podzbiorom.

Po drugie podczas oceny klasyfikatora bardzo często stosuje sie podzbiory zawierające z grubsza te sama wartość procentowa z rożnych klas docelowych.

Po trzecie ...


 Uczonych jest k modeli, a każdy z nich oceniany jest za pomocą poszczególnych zbiorów. W każdej iteracji jeden zbiór będzie przechowywany do testowania a, a pozostałych k-1 zbiorów jest używanych zbiorczo do uczenia modelu.

<img width="404" height="185" alt="obraz" src="https://github.com/user-attachments/assets/4502c803-0791-45a4-a8be-27bb96675c05" />

 
<img width="420" height="191" alt="obraz" src="https://github.com/user-attachments/assets/3ac2af8f-ebe0-407d-9979-c4c804069356" />
 
Metoda samowsportna jest metodą przepróbkowujaca (ang oversampling). Przeprowadza iteracyjnie losowanie danych ze zwracaniem zupełnie przypadkowo. Należy podać rozmiar próby i ilość iteracji.

<img width="377" height="206" alt="obraz" src="https://github.com/user-attachments/assets/182c8556-1144-4658-8610-da4885963c83" />


### Ocena modelu klasyfikacji

#### Klasyfikacja
<img width="395" height="244" alt="obraz" src="https://github.com/user-attachments/assets/6c68d4eb-b704-4bbd-944f-177a2affe029" />
<img width="537" height="165" alt="obraz" src="https://github.com/user-attachments/assets/d2ba455a-b4de-46a3-a205-7963e3712b88" />


W przypadku wykrywania spamu mamy do czynienia z klasyfikatorem binarnym czyli algorytmu przewidującego przynależność obiektu do jednej z dwóch klas.



Pomiar dokładności za pomocą sprawdzianu krzyżowego
Dokładność nie stanowi dobrej miary wydajności modelu, zwłaszcza w przypadku wypaczonych zbiorów danych (ang. skewed datasets; sa to takie zbiory danych, w których niektóre klasy występują znacznie częściej od pozostałych.

#### macierzy pomyłek
Zdecydowanie lepszym sposobem oceny wydajności modelu jest analiza macierzy pomyłek (ang. confusion matrix). Ogólna koncepcja polega tu na zliczaniu przypadków zaklasyfikowania próbek z klasy A jako przykładów należących do klasy B dla wszystkich par A/B. Każdy rzad w macierzy pomyłek reprezentuje rzeczywista klasę, natomiast kolumna symbolizuje przewidywana klasę. Doskonały klasyfikator uzyskiwał by wyłącznie przykłady prawdziwie pozytywne i prawdziwie negatywne, zatem niezerowe wartości w macierzy pomyłek mieściłyby się w głównej przekątnej(od lewego górnego do prawego dolnego rogu).

<img width="338" height="237" alt="obraz" src="https://github.com/user-attachments/assets/4e7e08b7-c474-4f4e-9249-0ced35a04632" />
<img width="368" height="240" alt="obraz" src="https://github.com/user-attachments/assets/55aaab4e-d010-47fb-a636-7e6add0ed446" />
<img width="359" height="139" alt="obraz" src="https://github.com/user-attachments/assets/99c6b827-755a-4335-9540-8a58a52b7cab" />


* prawdziwie pozytywne (PP)
* prawdziwie negatywne (PN)
* fałszywie pozytywne (FP)
* fałszywie negatywne (FN)

Na podstawie macierzy pomyłek możemy określić rożne parametry modelu predykcyjnego:

* Dokładność (accuracy) - jest stosunkiem prawidłowo sklasyfikowanych obiektów do wszystkich możliwych przypadków.

<img width="154" height="54" alt="obraz" src="https://github.com/user-attachments/assets/a1f9c60a-6861-4576-aca0-c8c5e14c41c5" />
<img width="284" height="56" alt="obraz" src="https://github.com/user-attachments/assets/f03e4fb7-4c83-4375-842f-1ce0e9c55ff7" />


* Precyzja - odpowiada na pytanie: do jakiego stopnia model ma racje gdy twierdzi ze ma racje

<img width="319" height="49" alt="obraz" src="https://github.com/user-attachments/assets/29573df7-a810-4c09-932a-7dd3f568d1d0" />

* Czułość (pełność) - odsetek przypadków pozytywnych w całkowitej liczbie rzeczywistych przypadków w zestawie danych

<img width="304" height="54" alt="obraz" src="https://github.com/user-attachments/assets/627c5ec2-5aba-469a-a033-bbce15de99cd" />

* Wskaźnik F1 - średnia harmoniczna precyzji i czułości 
<img width="229" height="54" alt="obraz" src="https://github.com/user-attachments/assets/161a4231-535f-4e81-9410-3c28d38d9857" />
Wada wskaźnika F1 jest w pewnych sytuacjach wspomniana równowaga precyzji i czułości, ponieważ niekiedy jeden miernik powinien być większy niż drugi





Błąd możemy interpretować jako iloraz sumy wszystkich fałszywych przewidywań przez sumę wszystkich prognoz:
 
<img width="261" height="60" alt="obraz" src="https://github.com/user-attachments/assets/af787f95-7493-4821-95ef-fd7bd99b8922" />

Dokładność predykcji można wyliczyć bezpośrednio z błędu
<img width="257" height="52" alt="obraz" src="https://github.com/user-attachments/assets/61feab10-1045-4cf5-a845-b18d7c2d8b65" />



Odsetek prawdziwie pozytywnych (OPP ang. true positive rate) i odsetek fałszywie pozytywnych (OFP ang. false positive rate) to metryki skuteczności użyteczne zwłaszcza w przypadku niezrównoważonych klas:
<img width="207" height="96" alt="obraz" src="https://github.com/user-attachments/assets/872c92f5-3552-4b9f-8bc8-f49c25fbf6d3" />



Precyzja (PRE; ang. precision)  ocenia dokładność pozytywnych prognoz.
```
Precyzja=PP/PP+FP
Czułość=PP/PP+FN  - inaczej pełność (PEŁ; ang. recall)
```
<img width="202" height="87" alt="obraz" src="https://github.com/user-attachments/assets/d2423295-bd46-48f7-95c4-b6aef658ee2c" />

<img width="236" height="53" alt="obraz" src="https://github.com/user-attachments/assets/67bbf02d-0a63-4a29-b1df-49bd332588e6" />
<img width="223" height="68" alt="obraz" src="https://github.com/user-attachments/assets/a5bc42f7-2af2-431b-9cb6-209351efcf72" />


Waga tych miar zależny od problemu. Jeśli niewykrycie pewnych przypadków ma poważne konsekwencje (np. niewykrycie klientów którzy zamierzają zrezygnować) to powinniśmy dążyć do maksymalizacji wartości recall.

Jesli natomiast nie wybranie wszystkich interesujacych nas przypadków przez model nie stanowi problemu, natomiast chcemy uniknać przypadków false positive to powinnismy dazyc do optymalizacji wartosci precision.

<img width="482" height="807" alt="obraz" src="https://github.com/user-attachments/assets/7292bcde-47e8-49ae-9aef-18d0983afaed" />
<img width="535" height="873" alt="obraz" src="https://github.com/user-attachments/assets/4eb1ea08-6937-46e2-abd9-3ef3adc983ff" />



W praktyce często wygodnie jest połączyć precyzje i czułość w jeden wskaźnik zwany wynikiem F1, zwłaszcza jeśli potrzebujemy jednego wskaźnika do porównania dwóch klasyfikatorów. Wynik F1 stanowi średnia harmoniczna precyzji i czułości. Wynik F1 faworyzuje klasyfikatory mające zbliżone wartości i czułości. Niestety nie możemy mieć wszystkiego na raz wraz ze wzrostem precyzji maleje czułość. To od charakteru problemu zależny która wartość jest dla nas ważniejsza.

<img width="194" height="57" alt="obraz" src="https://github.com/user-attachments/assets/d415c10c-32c7-4ab1-b242-0beba35ce1d1" />


Niestety nie mozemy miec wszystkiego naraz: wraz ze wzrostem precyzji maleje pełniość i odwrotnie.Zaleznać ta nazywamy kompromisem pomiedzy precyzją a pełnościa.


#### Krzywa ROC
Wykresy krzywej charakterystyki roboczej odbiornika (ang. receiver operating characteristic - ROC) sa bardzo dobrymi narzędziami doboru modelu klasyfikacyjnego, bazujacymi na jego skuteczności obliczonej na podstawie odsetka fauszywie pozytywnych i prawdziwie pozytywnych które wyliczamy przez przesuniecie progu decyzjnego klasyfikatora. 

Na osi pionowej (Y) przedstawia czułość (TPR), a na osi poziomej (X) odsetek fałszywie pozytywnych wyników (FPR, czyli 1 minus swoistość) dla każdego możliwego progu decyzji.

Linia przerywana na wykresie symbolizuje krzywą ROC całkowicie losowego klasyfikatora; dobry klasyfikator stara sie dąży do lewej górnej części wykresu.

Jednym ze sposobów porównania klasyfikatorów jest pomiar ich obszaru pod krzywą (ang. area under the curve - AUC). Obszar AUC w przypadku doskonałego klasyfikatora byłby równy 1, natomiast w całkowicie losowym klasyfikatorze ma on wartość 0,5.,

Krzywa ROC to krzywa wykreślona w kwadracie jednostkowym łącząca punkty o współrzędnych wyznaczonych przez [czułość i swoistość](https://pl.wikipedia.org/wiki/Czu%C5%82o%C5%9B%C4%87_i_swoisto%C5%9B%C4%87) dla różnych poziomów odcięcia. Wykreślając krzywą ROC, na osi x przedstawia się „1 minus swoistość”, czyli frakcję wyników fałszywie pozytywnych wśród wszystkich obiektów w rzeczywistości negatywnych (ang. false positive rate), zaś na osi y – czułość, czyli frakcję wyników wskazanych jako pozytywne wśród wszystkich obiektów rzeczywiście należących do klasy pozytywnej (ang. true positive rate).

Krzywa ROC jest narzędziem służącym do mierzenia i oceniania jakości modelów klasyfikujących. Stanowi wizualizacje skuteczności modelu. Tworzy ja dwuwymiarowy wykres prawdopodobieństwa odsetka FP (czyli swoistość) i odsetka PP (czyli czułość). Możemy także opisać obszar zajmowany przez model za pomocą wartości  AUC (ang. area under the curve) - obszar pod krzywą.

<img width="352" height="219" alt="obraz" src="https://github.com/user-attachments/assets/31f5e5bb-c404-4ecb-a479-5ba06b7381c3" />

W ramach krzywej ROC obszar AUC stanowi miare podzielności. Mowi nam on o zdolnosci modelu do rozdzielania klas. Im wyzsza wartosc AUC tym model jest lepszy w odróznieniu "oszustw" od "nieoszustw". W idealnym klasyfikatorze obszar AUC wynosi 1.

<img width="286" height="98" alt="obraz" src="https://github.com/user-attachments/assets/0266322b-0b0b-447c-912d-0cc2fd68f2b1" />
