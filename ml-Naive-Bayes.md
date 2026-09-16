---
tags:
  - algorithms
  - data-science
  - machine-learning
---

# Ml Naive Bayes

Bayes

Analiza danych to w przewazajacej mierze stawianie hipotez i ich weryfikacja. W ten sposób nasze pierwotne przekonania zostana potwierdzone lub nie. Weryfikacja postawionych hipotez wymaga od nas danych które zazwyczja jsa niekompletne. Dzieki wnioskowaniu bayesowskiemu mozemy na biezaco weryfikować nasze hipotezy wraz z otrymywaniem kolejnych danych.

Nasze pierwotne załozenia to zalozenia _a priori_ (bez zapoznania sie z faktami), czyli wnioskowanie o skutkach na podstaiew przyczyn. Przeciwieństwem wnioskowania _a priori_ jest wnioskowanie _a posteriori_ (oparte na faktach) czyli określanie przyczyn na podstawie skutków które zobaczylismy.

Twierdzenie Bayesa łaczy ze soba prawdopodobiuenstwoa posteriori z prawdopodobienstwem a priori. Twierdzeni to pozwala nam na okreslenie prawdopodobienstwa pewnych pryczyn, gdy znamy skutki (prawdopodobienstwo skutków).

<img width="218" height="56" alt="obraz" src="https://github.com/user-attachments/assets/fff88e43-9df7-4556-ae90-92f27c6b6dd9" />

Zgodnie z twierdzeniem Bayesa wiemy ze prawdopodobienstwo pewnej hipotezy pod warunkiem zaobserwowania pewnych dowodów P(H|E) mozna obliczyc, znajac prawdopodobienstwo wystapienia pewnych dowodów dla przyjetych wczesniej hipotez P(E|H) i proawdopodobienstwo wystapienia dowodu P(E) i hipotezy P(H).

Twierdzenie Bayesa jest podstawa naiwnego klasyfikatora bayesowskiego (ang. Naive Bayes classifier) który jest jednym z najpowszechniejszych algorytmów klasyfikacji. Przymiotnik "naiwny" wskazuje na założenie niezależności cech(danych wejsciowych modelu).

W przykadku filtru antyspamowego zakładamy ze słowa wystepujace w wiadomości sa od siebie niezależne, choć w rzeczywistości zależnosci takie moga wystepic.

<img width="257" height="56" alt="obraz" src="https://github.com/user-attachments/assets/63fd1d0b-90d9-4800-9de3-61602bc3c65f" />
