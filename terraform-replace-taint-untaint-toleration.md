---
tags:
  - devops
  - iac
  - terraform
---

# Terraform replace taint untaint toleration

```
terraform apply -replace="<address resource>"   # od v0.15.2
terraform taint [options] <address>             # deprecated
terraform untaint [options] <address>
```
