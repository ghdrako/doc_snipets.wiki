---
tags:
  - database
  - postgres
---

# Postgres tool teamboard pgadmin

### Graphics console
* https://wiki.postgresql.org/wiki/Community_Guide_to_PostgreSQL_GUI_Tools
* https://www.pgadmin.org/ 
* https://labs.dalibo.com/temboard
* https://dbeaver.io/ 
* https://pgmodeler.io/ Développer

Tematboard to pełniejsza konsola administracyjna. Szczotka obejmuje nadzór, pulpity nawigacyjne, zarządzanie sesjami w czasie rzeczywistym, wzdęcia, konfigurację i analizę wydajności.

### Backup
*  Logical Export :
  *  pg_back63 
* Physical buckup (PITR) :
  *  pgBackRest64, barman65 L

### Supervision
* https://github.com/OPMDG/check_pgactivity 
* https://bucardo.org/check_postgres/ 
* https://github.com/prometheus‑community/postgres_exporter 
* https://powa.readthedocs.io/en/latest/
* Nagios/Icinga2 :
  *  check_pgactivity – check_postgres 
  *  Prometheus : postgres_exporter 
  *  PoWA

### Audit
* https://pgbadger.darold.net/ 
* https://pgcluu.darold.net/ 
* pgBadger 
* pgCluu

### Migration 
*  Oracle, MySQL : ora2pg 
*  MySQL, SQL Server : pgloader Il
