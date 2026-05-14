* https://www.cybertec-postgresql.com/en/triggers-to-enforce-constraints/#what-is-wrong-with-our-trigger-constraint

Problem jest ze trigger nie widzi zmian nieskomitowanych w innej sesji przez MVCC wiec nie może wykryć race condition. 

Systemowe constrainty nie maja tego problemu. constrainty systemowe
NIE używają zwykłego MVCC.PostgreSQL ma specjalny kod w C dla:`UNIQUE,PRIMARY KEY,FOREIGN KEY` który potrafi:
* zaglądać do uncommitted tuples
* robić specjalne locki
* sprawdzać pending rows
PostgreSQL also checks rows that would normally not be visible

Unikalnosc z uzyciem tabeli unikalnosci i trigera dla tabel partycjonowanych jest bezpiieczny : trigger + registry table + UNIQUE bo unikalnosci plinuje PRIMARY KEY na registry table wiec uzywane sa specjalne mechanizmy postgresa zapobiegajace race condition co opisano wyzej.

Czyli niebezpieczne sa triggery w ktorych wykonujemy sql-a i na tej podstawie cos robimy bo podlegaja MVCC.