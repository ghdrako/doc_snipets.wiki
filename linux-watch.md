---
tags:
  - linux
  - sysadmin
---

# Linux watch

https://github.com/blacknon/hwatch
https://gitlab.com/depesz/shell_utils/-/blob/master/run_every
### Cykliczne wykonywanie polecen
```
$ watch ls -l 

$ watch -d ls -l  # -d różnice zostały zaznaczone np jak pojawi sie nowy plik

$ watch -n 60 -d ls -l  # -n okres aktualizacji w secundach

$ watch -t -n 0 ls -l   # -t nie wyswietlac tytulu  -n 0 - aktualizacja co 0.1s
```