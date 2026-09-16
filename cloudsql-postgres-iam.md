---
tags:
  - cloudsql
---

# Cloudsql postgres IAM

```
gcloud sql generate-login-token --impersonate-service-account=<service-account-name>

```

```
select rolename from pg_catalog.pg_roles 
```
Uzyj nazwy i tokenu jako hasla do dbeaver