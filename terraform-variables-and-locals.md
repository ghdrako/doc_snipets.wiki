### Using variables
In Terraform 0.12, you use this syntax: var.ip_range.
Old syntax: ${var.ip_range}
````
resource "google_project" "my_project" {
  name       = var.myproject_name
  project_id = var.project_id
  org_id     = var.org_id
}
````


### Four ways of having Terraform variable values
1. Defining variable values in the Terraform environment variables. Terraform will look for the values in the environment variable, starting with **TF_VAR_**, followed by the name of the declared variable
> $ export TF_VAR_rgname=example-rg
2. Store variable values in either a default supported file named **terraform.tfvars** or **terraform.tfvars.json** or in a file name ending with **.auto.tfvars** or **.auto.tfvars.json**.
````
terraform.tfvars:
rgname                  = "Terraform-rg"
rglocation              = "West Europe"
idle_timeout_in_minutes = 10
tags = {
  environment = "Preprod"
  Owner       = "Azure-Terraform"
}
allocation_method = "Dynamic"
public_ip_name    = "azure-example-pip"
````
````
variables.tf:
# variables for Resource Group
variable "ami" {
  description = "Name of the AMI"
  type        = string
}
variable "instance_type" {
  description = "Name of the instance type"
  type        = string
}

variable "var1" {}

terraform.tfvars:
ami           = "ami-a1b2c5d6" 
instance_type = "t1.micro"
````
To define input variable values in any other file you will be required to explicitly mention the filename:
````
terraform apply -var-file="testing.tfvars"
````
3. Having Terraform variable values is during runtime. If you defined the variable in main.tf or variables.tf and its input values are missing, then it will prompt you to provide respective variable values during the runtime itself
````
$ terraform plan

var.rglocation
  Resource Group location like West Europe etc.
  Enter a value:
````

```
terraform plan -var "nb_webapp=5"   # assign variable value overreade that defined in terraform files  

```
4. define a variable value directly as a default value while declaring the variables
````
variable "rgname" {
  description = "(Required)Name of the Resource Group"
  type        = string
  default     = "example-rg"
}
````

Precedende sequence: Environment variable values | values during runtime | terraform.tfvars | default values

### Validation rules
```
variable "location" {
  description ="The name of the Azure location"
  default ="West Europe"
  validation { # TF 0.13
    condition = can(index(["westeurope","westus"], var.location) >= 0)
    error_message = "The location must be westeurope or westus."
  }
}
```



***
### Locals
```
resource "random_string" "password" {
  length      = 16
  special     = true
  min_upper   = 2
  min_lower   = 2
  min_numeric = 2
  min_special = 2
}

locals {
  vmpassword = random_string.password.result
}
```
locals is just a local variable, having a map data type that contains a key and a value. It is used within the code by referencing local.key. In our example, we are storing a value of "random_string" "password" in vmpassword. So, wherever we want to reference or use this local variable in the Terraform configuration code, we can define **local.vmpassword** and it will automatically take the content of it. 
```
resource "azurerm_key_vault_secret" "key_vault_secret" {
  name         = var.keyvault_secret_name
  value        = local.vmpassword
  key_vault_id = azurerm_key_vault.key_vault.id
  tags         = var.custom_tags
}
```

```
locals {
  subnets = {
    for x in var.subnets :
    "${x.subnet_region}/${x.subnet_name}" => x
  }
}
```