Drzewo decyzyjne stanowii jedna z najlepiej poznanych technik klasyfikacji. Można go uzywać w obydwu typach uczenia nadzorowanego (zadania klasyfikacji oraz regresji). Jgo struktura decyzyjnaprzypomina drzewo i odwzorowuje sposób myślenia człowieka, dzieki czemu łatwiej zrozumieć i interpretować wyniki. Mozemy sprawdzic tez logike kryjąca sie za przewidywaniami.

Drzewa decyzyjne składaja sie z 3 głównych elementów, wezla wewnetrznego,rozgałęzienia i liscia. Tutaj każdy  koncowy element symbolizuje cechę, połaczenia miedzy węzłami oznacza regułę decyzyjna lub regulę podziału, natomiast w lisciach przechowywane sa wyniki predykcji. Pierwszym(głównym) węzłem jest korzeń (ang. root node). Dzieli on dane na podstawie cech lub wartości atrybutów. Dzielimy dane rekurencyjnie az do chwili gdy wszystkie elementy będą sie odnosic do tej samej klasy, lub do wyczerpania wszystkich kolumn,Istnieje wiele różnych algorytmów drzew decyzyjnych, np. CART, ID3, C4.5 czy CHAID. W bibliotece scikit-learn dostepne sa CART i ID3.
W algorytmie CART (ang. Classification and Regresion Tree) do wyboru najlepszej kolumny służy tu wskażnik Giniego. Wskaźnik ten stanowi różnice pomiedzy sumą kwadratów prawdopodobieństw każdej klasy a wartościa 1. Cecha lub kolumna o najmniejszej wartości wskaźnika Giniego jest wybierana jako cecha stanowiąca podstawę podziału. Wartość wskaźnika Gimiego mieści się w zakresie pomiedzy 0 a 1. Jeśli wynosi ona 0, oznacza ze wszystkie elementy przynależą do jednej klasy, natomiast wartośc 1 świadczy o rozkładzie losowym wszystkich elementów. Wartość 0,5 swiadczy o równomiernym podziale pomiedzy poszczególne klasy: 

<img width="207" height="51" alt="obraz" src="https://github.com/user-attachments/assets/4122a724-8e0e-4dfe-a5fe-8e4a9d661fb7" />

W algorytmie ID3 (ang. Iterative Dichotomizer 3) do wyboru atrybutów służy przyrost informacji lub entropia. Pojęcie entropi zostało wprowadzone przez Shanonna w celu mierzenia stopnia lub losowości zestawu danych. Cecha lub atrybut o najwiekszym przyroście informacji posłuży do podzialu danych. Wartośc 0 entropi oznacza istnienie tylko jednej klasy, natomiast wartość 1 świadczy o równomiernym rozkladzie elementów.

<img width="246" height="56" alt="obraz" src="https://github.com/user-attachments/assets/259ba831-7f8f-47cc-868b-9c58a1a6428e" />

Proces budowy klkasyfikatora drzewa decyzyjnego:

<img width="536" height="246" alt="obraz" src="https://github.com/user-attachments/assets/05a86b35-98ee-4e18-97ba-bb2d698f0407" />



 