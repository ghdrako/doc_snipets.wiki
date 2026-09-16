---
tags:
  - networking
  - sysadmin
---

# Network performance iperf

* https://iperf.fr/iperf-doc.php
* https://www.dell.com/support/kbdoc/pl-pl/000139427/testowanie-dostepnej-przepustowosci-sieci-za-pomoca-narzedzia-iperf

Przykładowe polecenia uruchamiają test jednokierunkowy o rozmiarze bufora wynoszącym dwa megabajty.  Test trwa 30 sekund i wyświetla wyniki co sekundę. 
1. Download [iperf.fr](http://iperf.fr/)
2. Na serwerze, który będzie odbierał dane, otwórz okno poleceń z podwyższonym poziomem uprawnień i wykonaj następujące polecenie: 
```
iperf.exe –s –w 2m
```
3. Na serwerze, który będzie wysyłał dane, otwórz okno polecenia z podwyższonym poziomem uprawnień i wykonaj następujące polecenie: 
```
iperf –c x.x.x.x –w 2m –t 30s –i 1s
```
W miejsce x.x.x.x wpisz adres IP serwera z kroku 2.
4. Przejrzyj dane zwrócone na serwerze z kroku 3. 

Server
```
iPerf3 -s          # Start server default listen on port 5001
iPerf3 -s -p 7575  # specify custom port
```
Client 
```
iPerf3 -c <server_ip> -p 7575        # default test time 20s
iPerf3 -c 10.10.10.1 -p 7575 -bidir  # measure the throughput both upstream and downstream
```