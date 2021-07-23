Loops supported by Terraform:
* count: Looping over resources
* for_each: Looping over resources and 
* dynamic block: for each  inline blocks within a resource
* for: Looping over defined lists and maps

***
### count expression
count indexes start with zero. If count=3 then count.index will be 0,1,2 .
If we want start to 1 then chanege ${count.index} on ${count.index+1}

````
# To Create 3  Resource Groups
resource "azurerm_resource_group" "example" {
  count = 3
  name     = "Terraform-rg${count.index}"
  location = "West Europe"
}
````

````
# Use customised name for 3 resource groups
variable "rg_names" {
  description = "list of the resource group names"
  type        = list(string)
  default     = ["Azure-rg", "AWS-rg", "Google-rg"]
}

resource "azurerm_resource_group" "example" {
  count = length(var.rg_names)
  name     = var.rg_names[count.index]
  location = "West Europe"
}
````

** feature flag ** by count
```
resource "azurerm_application_insights" "appinsight-app" {
  count = use_appinsight == true ? 1 : 0
  ....
}
```

**length function** that returns the number of items in the given list.

To read an attribute from a specific resource, then you would be required to define it in the following way:
````
<PROVIDER>_<TYPE>.<NAME>[INDEX].ATTRIBUTE
````
````
# Get id first created resource group
output "rg_id" {
  value       = azurerm_resource_group.example[0].id
  description = "The Id of the resource group"
}

# get ids all created rg
output "All_rg_id" {
  value       = azurerm_resource_group.example[*].id
  description = "The Id of all the resource group"
}
````
Limitation
* When using count over an entire resource, you won't be able to use count within a resource to loop an inline code block. 
* Limitation with count is what will happen if you try to make any changes to your defined list.

Terraform treats that resource as a list or array of resources and because of that, it is used to identify each resource defined within the array by its positional index in that array. The internal representation of these resource groups looks something like this when you run terraform apply:
````
azurerm_resource_group.example[0]: Azure-rg
azurerm_resource_group.example[1]: AWS-rg
azurerm_resource_group.example[2]: Google-rg
````
When you remove an item from the middle of an array, all the items after it shift back by one, so after running plan with just two items, Terraform's internal representation will be something like this:
````
azurerm_resource_group.example[0]: Azure-rg
azurerm_resource_group.example[1]: Google-rg
````
Teraform remove AWS-rg as we want and recreate Google-rg because change position but is not intended 

***

### for_each expression

````
# To Create Resource Group

resource "azurerm_resource_group" "example" {
  for_each = toset(var.rg_names)
  name     = each.value
  location = "West Europe"
}
````
**toset function** convert the var.rg_names list into a set of strings. **for_each** only supports a set of strings and maps in the resource code block. 

We can use a for_each expression for the inline code block inside the resource code block. Dynamically, we will try to have multiple subnets within the virtual network in Azure. 
````
resource "azurerm_resource_group" "example" {
  name     = "Terraform-rg"
  location = "West Europe"
}

resource "azurerm_virtual_network" "vnet" {
  name                = var.vnet_name
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  address_space       = var.address_space
  dynamic "subnet" {
    for_each = var.subnet_names
    content {
      name           = subnet.value.name
      address_prefix = subnet.value.address_prefix
    }
 }
}

variable "subnet_names" {
  default = {
    subnet1 = {
      name           = "subnet1"
      address_prefix = "10.0.1.0/24"
    }
    subnet2 = {
      name           = "subnet2"
      address_prefix = "10.0.2.0/24"
    }
  }
}

variable "vnet_name" {
  default = "terraform-vnet"
}

variable "address_space" {
  default = ["10.0.0.0/16"]
}
````
***
### for expression
for expression allows the construction of a list or map by transforming and filtering elements in another list or map.

for expression can be use for both list and map. The following is the syntax for defining the for expression in a code block:
````
[for <ITEM> in <LIST> : <OUTPUT>]
[for <KEY>, <VALUE> in <MAP> : <OUTPUT>]
````

````
variable "cloud" {
  description = "A list of cloud"
  type        = list(string)
  default     = ["azure", "aws", "gcp"]
}

output "cloud_names" {
  value = [for cloud_name in var.cloud : upper(cloud_name)]
}
````
````
variable "cloud_map" {
  description = "map"
  type        = map(string)
  default = {
    Azure = "Microsoft"
    AWS   = "Amazon"
    GCP   = "Google"
  }
}

output "cloud_mapping" {
  value = [for cloud_name, company in var.cloud_map : "${cloud_name} cloud is founded by ${company}"]
}
````

````
variable "subnet_numbers" {
  description = "List of 8-bit numbers of subnets of base_cidr_block that should be granted access."
  default = [1, 2, 3]
}


resource "aws_security_group" "example" {
  name        = "friendly_subnets"
  description = "Allows access from friendly subnets"
  vpc_id      = var.vpc_id

  ingress {
    from_port = 0
    to_port   = 0
    protocol  = -1

    # For each number in subnet_numbers, extend the CIDR prefix of the
    # requested VPC to produce a subnet CIDR prefix.
    # For the default value of subnet_numbers above and a VPC CIDR prefix
    # of 10.1.0.0/16, this would produce:
    #   ["10.1.1.0/24", "10.1.2.0/24", "10.1.3.0/24"]
    cidr_blocks = [
      for num in var.subnet_numbers:
      cidrsubnet(data.aws_vpc.example.cidr_block, 8, num)
    ]
  }
}
````

