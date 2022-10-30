### Wyswietlanie listy zdalnych repozytoriow
```
git clone <url>
cd <repo>
git remote     # jesli repo zostalo sklonowane to zwroci origin poniewaz Git domyslnie domyslnie w ten sposob nazywa wszystkie klonowane repozytoria
git remote -v  # zwroci dodatkowo adresy url dla repozytoriow zdalnych. Kazde ma domyslnie 2 adresy dla odczytu i zapisu
```

### Dodanie zdalnego repozytorium
```
git remote # zwraca origin
git remote add pb  <url> # dodanie repo Paula
git remote -v # zwroci origin i pb z url-ami pb 
git fetch pb # pobranie repo Paula lokalnie
# Od teraz galaz master z repozytorium Paula bedzie dostepna lokalnie pod nazwa pb/master
```

### Pobieranie i wypychanie zmian do zdalnego repozytorium
```
git fetch [nazwa-zdalna]

# Jesli sklonujem repozytorium to automatycznie przydzielona mu jest nazwa origin 
git fetch origin # pobranie zmian ze sklonowanego repozytorium ktore na nim zaszly od czasu klonowania lub poprzedniego fetcha  - nie jest wykonywane automatyczne zlaczenie

# Jesli jakas galez lokalna zostala skonfigurowana tak ze sledzi zdalan galaz za pomoca git pull mozna pobrac zmiany i zlaczyc z lokalna galezia

```
### Wypychanie zmian do zdalnego repozytorium
```
git push [nazwa-servera] [nazwa-galezi]
# Jesli chcesz wypchnac swoja galaz master do serwera o nazwie origin:
git push origin master
# polecenie zadziala jesli repozytorium zdalne nie bylo zmieniane od czasu klonowania lub fetch-a/pull-a
```
### Sprawdzanie zdalnego repozytorium
```
git remote show  [nazwa serwera]
git remote show origin  # wyswietla ktore zdalne rep sa sledzone ktore lokalne branche sa powiazane ze zdalnymi przy git pull/push, ktorych juz nie ma w zdalych i jakie sa nowe branche ktorych nie masz lokalnie
```
### Usuwanie zdalnych repozytoriow i zmienianie ich nazwy
```
git remote rename   # pozwala ustawic nowa nazwe zdalnego serwera
git remote rename pb paul # zmiana z pb na paul
git remote
```
```
git remote rm paul # usuniecie z repo informacji o zdalnym repozytorium
git remote
```
