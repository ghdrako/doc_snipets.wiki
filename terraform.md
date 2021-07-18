**Terraform Core** - uses RPCs to communicate with Terraform plugins and offers multiple ways to discover and load plugins for use.

**Terraform plugins** - All providers and provisioners are plugins that are defined in the Terraform configuration file. Both are executed as separate processes and communicate with the main Terraform binary via an RPC interface. Terraform has many built-in provisioners, while providers are added dynamically as and when required. 

Naming schema
* terraform-provider-<NAME>_vX.Y.Z
* terraform-provisioner-<NAME>_vX.Y.Z

https://www.terraform.io/docs/extend/how-terraform-works.html#plugin-locations

````
terraform init -plugin-dir=<PATH> # override the default plugin locations and search only the path that you had specified.
terraform init -upgrade           # check for new version from releases.hashicorp.com and upgrade only with .terraform/plugins/<OS>_<ARCH> (the automatic downloads directory)
terraform init -get-plugins=false # not download plugin
````

**Terraform providers** are the component that makes all the calls to HTTP APIs for specific cloud services, that is, AzureRM, GCP, or AWS.

**Terraform Registry** is the main directory of publicly available Terraform providers and hosts providers for most major infrastructure platforms. https://registry.terraform.io/

Providers can be defined within any file ending with .tf or .tf.json but, as per best practices, it's better to create a file with the name providers.tf or required_providers.tf

List of the Terraform community providers at https://www.terraform.io/docs/providers/type/community-index.html.

````
terraform fmt -recursive  # perform linting to all the Terraform configuration files present in the directory
````