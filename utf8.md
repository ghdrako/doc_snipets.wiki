* [Unicode Text Converter](https://qaz.wtf/u/convert.cgi)  - ku sa kroje a nie czcionki - w unicode literka moze wystapic w wielu krojach i ma inny kod
* https://unicode-table.com/en/blocks/
* https://pl.wikipedia.org/wiki/ISO_8859-2 mapowanie na unicde
Tablica Unocode Code Point jest na 16 milionow znakow 

Ą koduje sie na U+0104  - czyli mumer w tablicy zapisany hexa

Jak zakodowac te Cdoe points. Sa dwa sposoby UTF i UCF

UTF8 - rozbija wartosci na gajkty. Kazdy znak w UF* moze miec od 1-4 bajtow 

UTF16 - koduje maparmi bajtow czyli 16 bitow - kazdy znak moze byc kodowany jedna taka para albo dwoma parami (1 lub 2 16bit word)
np U+0104 
* UTF16LE: 04 01
* UTF16BE: 01 04


UTF32 - zadko uzywane do kodowania plikow - czesciej do przchowywania wewnetrznie w programach - przchowywanie w 32bit int przechowuje code point - czli 
        kazdy znak ma 4 bajty

USC-2 - uzywane bylo w windowsie - w wiekszosci porzypadkow nie rozni sie od UTF16LE ale jest ograniczony do 1 16bit word - uproszona wersja gdy myslano ze wystarczy 65tys znakow. W Xp jeszcze byl UCS-2 a od Vista UTF16LE