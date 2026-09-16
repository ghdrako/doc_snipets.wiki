---
tags:
  - internals
  - linux
  - performance
  - profiling
  - sysadmin
---

# Linux monitoring nmon

```
0 0 * * * /home/test/bin/nmon -f -s 60 -c 1440 -m /ora/admin/nmon/logs
```
Przełączniki NMON
* `-f` – tryb batch, zapisz wyniki do pliku
* `-s 60` – co 60 sekund wykonuj pomiar
* `-c 1440` – wykonaj 1440 pomiarów (1440×60 s = 86 400 s = 24 h)
* `-m /var/nmon/logs` – katalog, w którym NMON będzie zapisywał pliki wynikowe
