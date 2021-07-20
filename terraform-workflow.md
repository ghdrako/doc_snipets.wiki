Terraform life cycle works with terraform init, terraform plan, terraform apply, and terraform destroy.

### Terraform init

reasons to run the terraform init:
* When you have added a new module, provider, or provisioner
* When you have updated the required version of a module, provider, or provisioner
* When you want to change or migrate the configured backend

````
terraform init -h
````

Options:
* **-backend=true**: Configures the backend for this configuration.
* -backend-config=path: This can either be a path to a Hashicorp Configuration File (HCL) file with key/value assignments (same format as terraform.tfvars) or a key=value format. This is merged with what is in the configuration file, which can be specified multiple times. The backend type must be in the configuration itself.
* -from-module=SOURCE: Copies the contents of a given module into the target directory before initialization.
* -lock=true: Locks the state file when locking is supported.
* -no-color: If specified, the output won't contain any color.
* -plugin-dir: Directory containing plugin binaries. This overrides all default search paths for plugins and prevents the automatic installation of plugins. This flag can be used multiple times.

