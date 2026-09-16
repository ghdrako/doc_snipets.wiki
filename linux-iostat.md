---
tags:
  - linux
  - sysadmin
---

# Linux iostat

* http://www.igvita.com/2009/06/23/measuring-optimizing-io-performance/
* http://mituzas.lt/2009/03/11/iostat/
* http://jcole.us/blog/archives/2007/05/08/on-iostat-disk-latency-iohist-onward/
* http://www.pythian.com/news/247/basic-io-monitoring-on-linux/


Aplikacja iostat dostarcza statystyki Input/Output dla urządzeń, partycji i sieciowych systemów plików (NFS) oraz CPU. Iostat jest częścią pakietu sysstat. Aplikacja iostat dostarcza statystyki Input/Output dla urządzeń, partycji i sieciowych systemów plików (NFS) oraz CPU. Iostat jest częścią pakietu sysstat. 
```
iostat 1 5
```
* 1 -> wartości są co sekundę mierzone i wyświetlane
* 5 -> wartości są wyświetlane 5 razy, następnie aplikacja jest zamykana.
Pierwszy wiersz wyniku zawiera średnią wartość od ostatniego restartu. Wszystkie  wiersze wyniku przedstawiają poszczególne aktualne wartości.

```
iostat
iostat -x  # rozszerzone extendend statystyki
iostat -d  # tylko statystyki urządzeń (brak statystyk CPU)
iostat -c  # tylko statystyki CPU (brak statystyk urządzeń)
iostat -d  # lista informacji dla każdego podłączonego urządzenia osobno
iostat -xd
iostat -k # statystyki w kilobajtach lub megabajtach
ostat -h 2 3 # statystyki procesora i urządzenia z opóźnieniem
```