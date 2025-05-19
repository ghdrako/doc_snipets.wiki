```
# Znajdź lokalizację alert.log:
find $ORACLE_BASE -name "alert*.log"

# Lub standardowa ścieżka:
tail -f $ORACLE_BASE/diag/rdbms/NAZWA_BAZY/NAZWA_INSTANCJI/trace/alert_NAZWA_INSTANCJI.log
```

### alert_dip.log, alert_dip.log.N
```
tail -f alert_dip.log
```