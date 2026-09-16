---
tags:
  - backup
  - database
  - disaster-recovery
  - oracle
  - rman
---

# Oracle RMAN fra fast recovery area

Obszar szybkiego odzyskiwania to zarządzany przez Oracle katalog, system plików lub grupa dysków w  Automatic Storage Management. Został wprowadzony w wersji 10g i służy jako centralna lokalizacja przechowywania plików odzyskiwania. W związku z przedstawionym scenariuszem tworzenia kopii zapasowych dla małych i średnich baz danych, Obszar Szybkiego Odzyskiwania pełni rolę pośredniego magazynu dla kopii zapasowych na taśmach zewnętrznych. Oracle automatycznie zarządza tym obszarem i usuwa pliki, które nie są już potrzebne. Korzystanie z obszaru szybkiego odzyskiwania nie jest obowiązkowe, ale zapewnia wsparcie we wdrażaniu strategii odzyskiwania i ułatwia obsługę plików odzyskiwania. Jeśli chcesz korzystać z funkcji Flashback Database, konieczne jest zapisanie plików dziennika Flashback. Jeśli zdecydowano się na tworzenie kopii zapasowej na dysku lub chcesz używać dysków jako pośredniego magazynu do tworzenia kopii zapasowych na taśmach, powinieneś skonfigurować obszar szybkiego odzyskiwania. Obszar szybkiego odzyskiwania zawiera pliki stałe i przejściowe. Pliki stałe są aktywnie wykorzystywane przez bazę danych. Z drugiej strony pliki przejściowe są automatycznie usuwane, jeśli nie są już potrzebne w związku ze zdefiniowanymi zasadami przechowywania lub zostały zapisane na zewnętrznym urządzeniu do tworzenia kopii zapasowych. Tabela 5.4 zawiera przegląd wszystkich typów plików, które mogą być przechowywane w obszarze szybkiego odzyskiwania.


Obtain information about how much percentage is taken by the backup files from the fast recovery area
```
SELECT FILE_TYPE, 
       PERCENT_SPACE_USED 
  FROM V$RECOVERY_AREA_USAGE 
 WHERE PERCENT_SPACE_USED<>0 
ORDER BY PERCENT_SPACE_USED DESC;
```

```
archive log list;
SHOW PARAMETER db_recovery_file_dest;
SHOW PARAMETER db_recovery_file_dest_size;
ALTER SYSTEM SET db_recovery_file_dest_size=10G;
ALTER SYSTEM SET db_recovery_file_dest='/u02/oracle/fra';
```

* Create separate fast recovery disk group
* At least three days of recovery information
* Multiple databse can share FRA space