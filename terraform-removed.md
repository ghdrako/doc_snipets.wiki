In Terraform, the `removed` block, available from version 1.7, allows you to remove a resource from the Terraform state without destroying the underlying infrastructure. This is useful when you want to stop managing a resource with Terraform but don't want to delete it from your environment. It provides an alternative to the `terraform state rm` command, offering a safer and more predictable way to manage state changes
```
removed{
  from = module.cloud-clone-sql-prd.google_sql_user.users
  lifecycle {destroy = false}
}
removed{
  from = module.cloud-clone-sql-prd.google_sql_database_instance.instance
  lifecycle {destroy = false}
}



```