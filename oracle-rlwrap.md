---
tags:
  - database
  - oracle
---

# Oracle rlwrap

rlwrap to małe narzędzie, które „owija” interaktywne programy, dodając wsparcie dla historii i edycji linii (readline). 
Dzięki niemu w SQL*Plus możesz:
* używać strzałek do przywoływania poprzednich poleceń,
* edytować linię za pomocą skrótów (Ctrl-A, Ctrl-E, Ctrl-W itp.),
* przeszukiwać historię (Ctrl-R).
```
sudo yum install rlwrap
```
```
alias sqlplus='rlwrap -a sqlplus'
alias sqlplus='rlwrap -a -H ~/.sqlplus_history sqlplus' # Możesz też wskazać własny plik historii
```
* -a (–always-readline) gwarantuje, że nawet przy wyjściu z historyją rlwrap używa readline.
```
alias sqlplus='rlwrap sqlplus'
alias rman='rlwrap rman'
alias adrci='rlwrap adrci'
alias dgmgrl='rlwrap dgmgrl'
```