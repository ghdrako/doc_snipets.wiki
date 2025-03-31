Ważne jest, aby stworzyć odpowiednie środowisko. Należy pamiętać, że na serwerze może znajdować się wiele katalogów domowych Oracle i wiele baz danych. Aby ustawić prawidłowe środowisko użyj skryptu. 

Skrypt Oraenv‌ jest dostępny do ustawiania odpowiedniego środowiska. SID jest podawany jako parametr
Skrypt pobiera z pliku /etc/oratab więcej informacji
```
$ . oraenv
ORACLE_SID = [oracle] ? MITP
The Oracle base has been set to /u01/oracle
$ env|grep ORA
ORACLE_SID=MITP
ORACLE_BASE=/u01/oracle
ORACLE_HOME=/u01/oracle/product/19.0
```