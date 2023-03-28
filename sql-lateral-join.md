sql lateral join


Znajdz dla pracownika najlepszy z jego benefitow
```
select e.empno,e.depno,b.bonus
from emp e,
     LATERAL
     ( select bonus
        from dept_benefits d
       where d.deptno = e.deptno
      order by bonus desc
      fetch first 1 row only
    ) b
order by 1,3
```



```
select * from company
DEPTNO EMPS
10     CLARK,KING
20     ADAM,FORD,JOHN     



select c.deptno
       regex_substr(c.emps,'[^,]+', 1,indices.idx) as ename
  from
     company c,
     lateral (
        select level idx from dual
        connect by  leve <=
          length(regexp_replace(c.emps,'[^,]+'))+1
    ) indices

DEPTNO ENAME
10     CLARK
10     KING
20     ADAM
20     FORD
20     JOHN
```