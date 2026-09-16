---
tags:
  - database
  - database-admin
  - oracle
  - sysadmin
---

# Oracle admin alert tracę log

Wewnętrzne zarządzanie plikami incydentów i śledzenia odbywa się przy użyciu interfejsu ADRCI. Są one usuwane w zależności od zestawu zasad. Pliki te mogą jednak zajmować znaczną ilość miejsca na dysku. Plików śledzenia i incydentów nie należy usuwać ręcznie. Narzędzie ADRCI oferuje możliwość zwolnienia przestrzeni dyskowej bez naruszania jej wewnętrznej struktury, pod warunkiem, że powiązane pliki nie są już potrzebne do rozwiązania danego incydentu. Przykład usuwania starszych incydentów znajduje się w wykazie 1.56. W tym celu używa się narzędzia adrci. Spowoduje to usunięcie wszystkich zdarzeń starszych niż dwie godziny.

```
adrci> purge -age 120 -type incident

```

W niektórych sytuacjach jako administrator bazy danych chcesz monitorować dziennik alertów w formie tail
```
D:\Temp>adrci
adrci> show homes
adrci> set homes diag\rdbms\mitp\mitp
adrci> show alert -tail -f
```