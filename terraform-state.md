---
tags:
  - devops
  - iac
  - terraform
---

# Terraform state

### Mapping to the real world
Terraform requires some sort of database to map Terraform config to the real world. When your configuration contains a resource resource "google_compute_instance" "foo", Terraform uses this map to know that instance i-abcd1234 is represented by that resource.

Terraform expects that each remote object is bound to only one resource instance, which is normally guaranteed because Terraform is responsible for creating the objects and recording their identities in the state. If you instead import objects that were created outside of Terraform, you must verify that each distinct object is imported to only one resource instance.

If one remote object is bound to two or more resource instances, Terraform may take unexpected actions against those objects because the mapping from configuration to the remote object state has become ambiguous.

### Metadata
In addition to tracking the mappings between resources and remote objects, Terraform must also track metadata such as resource dependencies.

Terraform typically uses the configuration to determine dependency order. However, when you remove a resource from a Terraform configuration, Terraform must know how to delete that resource. Terraform can see that a mapping exists for a resource that is not in your configuration file and plan to destroy. However, because the resource no longer exists, the order cannot be determined from the configuration alone.

To ensure correct operation, Terraform retains a copy of the most recent set of dependencies within the state. Now Terraform can still determine the correct order for destruction from the state when you delete one or more items from the configuration.

This could be avoided if Terraform knew a required ordering between resource types. For example, Terraform could know that servers must be deleted before the subnets they are a part of. The complexity for this approach quickly becomes unmanageable, however: in addition to understanding the ordering semantics of every resource for every cloud, Terraform must also understand the ordering across providers.

Terraform also stores other metadata for similar reasons, such as a pointer to the provider configuration that was most recently used with the resource in situations where multiple aliased providers are present.


### Performance
In addition to basic mapping, Terraform stores a cache of the attribute values for all resources in the state. This is an optional feature of Terraform state and is used only as a performance improvement.

When running a terraform plan, Terraform must know the current state of resources in order to effectively determine the changes needed to reach your desired configuration.

For small infrastructures, Terraform can query your providers and sync the latest attributes from all your resources. This is the default behavior of Terraform: for every plan and apply, Terraform will sync all resources in your state.

For larger infrastructures, querying every resource is too slow. Many cloud providers do not provide APIs to query multiple resources at the same time, and the round trip time for each resource is hundreds of milliseconds. In addition, cloud providers almost always have API rate limiting, so Terraform can only request a limited number of resources in a period of time. Larger users of Terraform frequently use both the ```-refresh=false``` flag and the ```-target flag``` in order to work around this. In these scenarios, the cached state is treated as the record of truth.

### Syncing
In the default configuration, Terraform stores the state in a file in the current working directory where Terraform was run. This works when you are getting started, but when Terraform is used in a team, it is important for everyone to be working with the same state so that operations will be applied to the same remote objects.

[Remote state](https://www.terraform.io/docs/state/remote.html) is the recommended solution to this problem. With a fully featured state backend, Terraform can use remote locking as a measure to avoid multiple different users accidentally running Terraform at the same time; this ensures that each Terraform run begins with the most recent updated state.

### State locking
If supported by your [backend](https://www.terraform.io/docs/backends/), Terraform will lock your state for all operations that could write state. This prevents others from acquiring the lock and potentially corrupting your state.

State locking happens automatically on all operations that could write state. You won't see any message that it is happening. If state locking fails, Terraform will not continue. You can disable state locking for most commands with the ```-lock``` flag, but it is not recommended.

If acquiring the lock is taking longer than expected, Terraform will output a status message. If Terraform doesn't output a message, state locking is still occurring.

Not all backends support locking. View the list of [backend types](https://www.terraform.io/docs/backends/types/) for details on whether a backend supports locking.

### Workspaces
Each Terraform configuration has an associated [backend](https://www.terraform.io/docs/backends/index.html) that defines how operations are executed and where persistent data such as the Terraform state is stored.

The persistent data stored in the backend belongs to a workspace. Initially the backend has only one workspace, called default, and thus only one Terraform state is associated with that configuration.

Certain backends support multiple named workspaces, which allows multiple states to be associated with a single configuration. The configuration still has only one backend, but multiple distinct instances of that configuration can be deployed without configuring a new backend or changing authentication credentials

### Working with backends

A backend in Terraform determines how state is loaded and how an operation such as apply is executed. This abstraction enables non-local file state storage, remote execution, etc.

By default, Terraform uses the "local" backend, which is the normal behavior of Terraform you're used to. This is the backend that was being invoked throughout the previous labs.

Here are some of the benefits of backends:
* **Working in a team**: Backends can store their state remotely and protect that state with locks to prevent corruption. Some backends, such as Terraform Cloud, even automatically store a history of all state revisions.
* **Keeping sensitive information off disk**: State is retrieved from backends on demand and only stored in memory.
* **Remote operations**: For larger infrastructures or certain changes, terraform apply can take a long time. Some backends support remote operations, which enable the operation to execute remotely. You can then turn off your computer, and your operation will still complete. Combined with remote state storage and locking (described above), this also helps in team environments.

**Backends are completely optional**: You can successfully use Terraform without ever having to learn or use backends. However, they do solve pain points that afflict teams at a certain scale. If you're working as an individual, you can probably succeed without ever using backends.

When configuring a backend for the first time (moving from no defined backend to explicitly configuring one), Terraform will give you the option to **migrate your state to the new backend**. This lets you adopt backends without losing any existing state.

To be extra careful, we always recommend that you also manually back up your state. You can do this by simply copying your terraform.tfstate file to another location. The initialization process should also create a backup, but it never hurts to be safe!

#### terraform state command

The terraform state command provides a set of subcommands that
allow you to interact with the Terraform state in various ways.
##### a) Move/rename modules:
Use terraform state mv to move or rename
modules within your state file. This is helpful when
refactoring your infrastructure without losing
existing state data.
Here’s an example of moving a resource within the
state file:
```
terraform state mv aws_instance.example aws_instance.new_example
```
##### b) Safely remove resources from the state:
The terraform state rm command is useful for
safely removing resources from the state file without
destroying them in the actual infrastructure. This
can help when you need to remove a resource from
management by Terraform.
Here’s an example of removing a resource from
the state:
```
terraform state rm aws_security_group.example
```

##### c) Pull remote state:
The terraform state pull command allows you
to observe the current remote state without making
any changes. It is useful for retrieving the state data
stored in remote backends like S3.
Here’s an example of pulling the remote state:
```
terraform state pull
```
##### d) List and show resources:
The terraform state list and terraform state
show commands provide detailed information
about the resources managed by Terraform. These
commands help in debugging and understanding
your infrastructure state.
Here’s an example of listing resources and showing
details:
```
terraform state list
terraform state show aws_instance.example
```



All terraform state subcommands that modify the state write backup files. The path of these backup file can be controlled with -backup.

* **terraform state list** command is used to list resources within a Terraform state.
```
$ terraform state list                   # List all resources
$ terraform state list aws_instance.bar  # Filtering by Resource
$ terraform state list module.elb        # Filtering by Module
$ terraform state list -id=sg-1234abcd   # Filtering by ID
$ terraform state show docker_container.centos # show info about resource


```
* **terraform state rm** command is use to "forgot"/untrack/unmanage resource from terraform state
```
terraform state rm 'packet_device.worker'
```