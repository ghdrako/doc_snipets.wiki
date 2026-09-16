---
tags:
  - devtools
  - environment
---

# Vim

#### Copy line

On the the linii  press ``Y``(yank) in command mode.
Move to want to put and press ``p``(paste). 

### Vim

Com | Desc
--- | :----------------
w | przesuniecie o jeden wyraz do przodu
b | przesuniecie o jeden wyraz do tyłu
3w | przesuniecie o 3 wyrazy
$ | koniec wiersza
^ | poczatek wiersza
0 | poczatek wiersza „zero”
gg | poczatek pliku
Gg | koniec pliku:w
25G | skocz do wiersza 25
:7 | skocz do wiersza 7
/<string> | wyszukanie 
:tabnew | otworz nowa zakładkę
:buffers | lista buforow VIMa 
:sp | split
u | undo
ctrl+r | redo
zz | zapisanie wyniku I wyjscie z vima

#### Remove ^M at the end of lines
```
$ vi file
:set fileformat=unix
:wq
```
or
```
$ vi file
:%s/^V^M//g
:wq
```
or
```
dos2unix file
```

#### ponumerowane linii
```
:set number
```


### NERDtree plugin

Com | Desc
--- | :----------------
:Bookmark <name>  | utworz bookmark
B | wyswietl/ukryj bookmarki powyzej drzewa katalogow
:bd | zamkniecie drzewka katalogow 
:NERDTreeToggle | otworzenie drzewka katalogow w osobnym panelu po lewej
:NERDTreeToggleClose | wylaczenie plaginu
`<c-w>` | przełaczania się miedz panelami
`<c-w> [l\r]` | zamiana panelow
m | NERDTree menu  - map <F2> :NERDTreeToggle<CR> w .vimrc
ma <nowy_plik> | utworz nowy plik w aktualnym katalogu