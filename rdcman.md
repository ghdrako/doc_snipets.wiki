---
tags:
  - rdcman
---

# Rdcman

RDCMan (Remote Desktop Connection Manager) konfiguruje się tak: serwer docelowy, to <adres cyberark-a http>, a użytkownik, to użytkownik domenowy Nxxxxxxx i jego hasło domenowe.

dla RDP/SSH) W zakładce „connection settings” należy wpisać tzw. „connection string”:
```
PSM /u [Txxxxxxx@bank.ad.pkobp.pl](mailto:Txxxxxxx@bank.ad.pkobp.pl) 
```
* ``/u użytkownik docelowy`` (techniczn /a adres.serwera.pkobp.pl /c PKO-PSM-SSH-FullScry Txxxxxxx) który ma zostać zalogowany na systemie, wraz z adresem domeny po „@”
* ``/a adres docelowego systemu`` – domenowy lub IP
* ``/c Connection Component`` – to, co poprzednio z listy rozwijalnej (rozdzielczości


RDCan korzysta z konfiguracji w plikach *.rdg. Wystarczy taki plik otworzyc i przywrocimy konfiguracje jesli znieknela.  Mozna tez sprawdzic w `C:\Users\TwojaNazwaUżytkownika\Documents\`. Rob backup pliku *.rdg !!!