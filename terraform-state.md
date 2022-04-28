All terraform state subcommands that modify the state write backup files. The path of these backup file can be controlled with -backup.

* **terraform state list** command is used to list resources within a Terraform state.
```
$ terraform state list aws_instance.bar  # Filtering by Resource
$ terraform state list module.elb        # Filtering by Module
$ terraform state list -id=sg-1234abcd   # Filtering by ID
