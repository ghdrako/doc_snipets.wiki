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