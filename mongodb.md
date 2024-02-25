#### Kolekcje

#### Find
* pobieranie "wszystkie" dokumenty - stremming danych - założony zostanie kursor i domyślnie dostaniemy 20 dokumentów iterująca sterownik będzie wysylal getMore(). Kazdy sterownik zapewnia mechanizm streemingu danych. Kursor nie jest izolowany - jesli dojda dokumenty to pojawiasie w kursorze. Klient mongodb opiera sie na sterowniku node.js. Find domyslnie streemuje dane za pomoca kursora. Jesli nieaktywnosc to kursor jest zamykany domyslnie po 10 minutach
```
db.me.find()
```

#### projekcja
```
db.<colection>.find(<where>,<projection>)
db.me.find({},{name : 1})  # domyślnie dorzuca tez id
db.me.find({},{name : 1, _id : 0}) # wymuszamy by nie zwrócił id
db.me.find({"name" : "Artur"}).sort("age")  # sortowanie
db.me.find({"name" : "Artur"}).skip(10) 
db.me.find({"name" : "Artur"}).limit(10) 
```

#### Filtorwania - selekorory zapytan $ne $gt 
```

```
