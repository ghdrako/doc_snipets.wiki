#### Weryfikacja czy resource manager włączony
```
SELECT VALUE 
FROM V$PARAMETER 
WHERE NAME = 'resource_manager_plan';

SHOW PARAMETER RESOURCE_MANAGER_PLAN;
```
Jeśli wynik to (null) lub pusty → Resource Manager jest wyłączony


#### Właczenie resource manager
```
ALTER SYSTEM SET RESOURCE_MANAGER_PLAN = 'LIMIT_TABLEAU_CPU' SCOPE=BOTH;
```


#### Właczenie tranzakcji resource manager - wymagane przy z mianach w resource manager
```
EXEC DBMS_RESOURCE_MANAGER.CREATE_PENDING_AREA();
```
Bez tego zmiany w resource manager spowoduja blad: ORA-29364: pending area is not active
#### Utworzenie consumer grupy
```
BEGIN
  DBMS_RESOURCE_MANAGER.CREATE_CONSUMER_GROUP(
    CONSUMER_GROUP => 'TABLEAU_GROUP',
    COMMENT        => 'Grupa dla użytkownika Tableau');
END;
/
```

####  Przypisz użytkownika do tej grupy
```
BEGIN
  DBMS_RESOURCE_MANAGER.SET_CONSUMER_GROUP_MAPPING(
    ATTRIBUTE      => 'ORACLE_USER',
    VALUE          => 'TABLEAU_USER',
    CONSUMER_GROUP => 'TABLEAU_GROUP');
END;
/
```

#### Utwórz plan zasobów 
```
Utwórz plan zasobów (Resource Plan)

BEGIN
  DBMS_RESOURCE_MANAGER.CREATE_PLAN(
    PLAN    => 'LIMIT_TABLEAU_CPU',
    COMMENT => 'Plan ograniczający Tableau do 10% CPU');
END;
/
```

#### Utworzenie planu z dynamicznym throttlingiem CPU
```

BEGIN
  DBMS_RESOURCE_MANAGER.CREATE_PLAN_DIRECTIVE(
    PLAN            => 'LIMIT_TABLEAU_CPU',
    GROUP_OR_SUBPLAN=> 'TABLEAU_GROUP',
    COMMENT         => 'Ograniczenie Tableau – niski priorytet',
    MGMT_P1         => 1);

  DBMS_RESOURCE_MANAGER.CREATE_PLAN_DIRECTIVE(
    PLAN            => 'LIMIT_TABLEAU_CPU',
    GROUP_OR_SUBPLAN=> 'OTHER_GROUPS',
    COMMENT         => 'Reszta systemu – wysoki priorytet',
    MGMT_P1         => 9);
END;
/
```
#### Zatwierdzenie zmian w planie
```

EXEC DBMS_RESOURCE_MANAGER.SUBMIT_PENDING_AREA();
```

#### Właczenie planu zasobow
```
ALTER SYSTEM SET RESOURCE_MANAGER_PLAN = 'LIMIT_TABLEAU_CPU' SCOPE=BOTH;
```

#### Weryfikacja
```
SELECT PLAN, STATUS FROM DBA_RSRC_PLANS WHERE PLAN = 'LIMIT_TABLEAU_CPU'; -- STATUS = ACTIVE => plan jest aktywny
SELECT CONSUMER_GROUP FROM DBA_RSRC_CONSUMER_GROUPS WHERE CONSUMER_GROUP = 'TABLEAU_GROUP';  -- weryfikacja istnienia grupy
SELECT * FROM DBA_RSRC_GROUP_MAPPINGS WHERE ATTRIBUTE = 'ORACLE_USER' AND VALUE = 'TABLEAU_USER'; -- weryfikacja czu user przypisany do grupy
```
Weryfikacja ograniczen planu:
```
SELECT GROUP_OR_SUBPLAN, CPU_P1 
FROM DBA_RSRC_PLAN_DIRECTIVES 
WHERE PLAN = 'LIMIT_TABLEAU_CPU';
```

```
SELECT SESSION_ID, CONSUMER_GROUP 
FROM V$RSRC_SESSION_INFO 
WHERE CONSUMER_GROUP = 'TABLEAU_GROUP';
```

Oracle nie raportuje wprost % CPU per user, ale możesz użyć:
```
SELECT s.username, r.consumer_group, r.cpu_waits, r.cpu_wait_time
FROM v$session s
JOIN v$rsrc_session_info r ON s.sid = r.session_id
WHERE s.username = 'TABLEAU_USER';
```
CPU_WAITS i CPU_WAIT_TIME pokazują, jak często sesja musiała czekać na przydział CPU – co oznacza throttling.