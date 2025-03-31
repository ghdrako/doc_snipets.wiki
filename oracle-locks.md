Blokady na poziomie aplikacji, tj. blokady wierszy i tabel, mają tę negatywną cechę, że znacznie utrudniają wykonywanie. Domyślnie sesja oczekująca jest blokowana do momentu zwolnienia blokady przez sesję oczekującą. Aby to zrobić, konieczne jest zidentyfikowanie sesji blokujących i oczekujących.

Identyfikuje sesje blokując i sesje oczekujace
```
SELECT h.sid locking_sid,s.status status,s.program program_holding,
w.sid waiter_sid,sw.program program_waiting
FROM v$lock h,v$lock w,v$session s,v$session sw
WHERE (h.id1, h.id2) IN
(SELECT id1, id2 FROM v$lock WHERE request = 0
INTERSECT
SELECT id1, id2 FROM v$lock WHERE lmode = 0)
AND h.id1 = w.id1 AND h.id2 = w.id2 AND h.request = 0
AND w.lmode = 0 AND h.sid = s.sid AND w.sid = sw.sid;
```
