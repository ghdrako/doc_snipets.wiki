All terraform state subcommands that modify the state write backup files. The path of these backup file can be controlled with -backup.

* **terraform state list** command is used to list resources within a Terraform state.
```
$ terraform state list                   # List all resources
$ terraform state list aws_instance.bar  # Filtering by Resource
$ terraform state list module.elb        # Filtering by Module
$ terraform state list -id=sg-1234abcd   # Filtering by ID
$ terraform state rm 'packet_device.worker' # remove packet_device called worker from your existing state

```
* **terraform state rm** command is use to "forgot"/untrack resource fro terraform state
```
terraform state rm 'packet_device.worker'
```