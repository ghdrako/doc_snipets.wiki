Ciekawy sposob bez potrzeby indeksu jesli na id tranzakcji jest sekwencja i da sie przewidziec ile wartosci wstecz potrzebujemy - go trx_id jest zaindekspowana jako pk
```
select now()- inserted_at >= '5 minutes'::interval
from events 
where id > (currval('events_id_seq') - 5*(1000000/30))
```

Prroblem
potrzebujemy dla kart cred i charge wygenerowac tx za poprzedni dzien (tx_date) ewentualnie jeszcze do 30 dni sie cofnac jeli sie cos nie udalo

Schemat działania wygląda tak:

1. Stary indeks zostaje aktywny
  * Zapytania nadal korzystają z niego.
  * Nie blokujesz wstawiania ani replikacji.

2. Tworzysz nowy indeks `CONCURRENTLY` - przesuwamy punkt odcięcia poprzedni był na '2025-05-01' a teraz będzie '2025-08-01'
```
CREATE INDEX CONCURRENTLY idx_transactions_recent_charge_credit_new
ON transactions(tx_date, card_type)
WHERE tx_type IN ('charge','credit')
  AND tx_date >= '2025-08-01';
```
  * Nowy indeks buduje się równolegle, nie blokując tabeli. Wazne bo tabela docelowa w replikacji logicznej.
  * Zapytania i wstawienia działają normalnie.
3. Testujesz i przełączasz zapytania
  * Sprawdzasz, że nowy indeks faktycznie przyspiesza raporty.
  * Możesz np. wymusić użycie nowego indeksu w zapytaniach przez hint (`SET enable_indexscan = on/off`) jeśli potrzebne.

4. Usuwasz stary indeks
```
DROP INDEX CONCURRENTLY idx_transactions_recent_charge_credit;
```


