Są dwa sposoby modyfikacji danych w tabeli za pomocą wartości pobranych z innej tabeli. Pierwszy z
nich to podzapytanie w klauzuli ``SET``
```
UPDATE pracownicy
SET imie = (select imie from pracownicy where nazwisko = 'Nowak')
WHERE nazwisko = 'Kowalski';
```
Drugi sposób to użycie klauzuli ``FROM``
```
UPDATE pracownicy
SET imie = p.imie
FROM pracownicy p
WHERE pracownicy.nazwisko = 'Kowalski'
AND p.nazwisko = 'Nowak';
```

Opcjonalna klauzula ``RETURNING`` pozwala na zwrócenie poszczególnych kolumn lub całych rekordów
które zostały zmodyfikowane
```
UPDATE pracownicy
SET imie = p.imie
FROM pracownicy p
WHERE pracownicy.nazwisko = 'Kowalski'
AND p.nazwisko = 'Sienkiewicz'
RETURNING *;
```