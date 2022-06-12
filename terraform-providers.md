````
main. tf:
terraform {
  required_version = ">= 1.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "2.54.0"
    }
  }
}

# Configure the Microsoft Azure Provider
provider "azurerm" {
  features {}
  subscription_id    = "...."
  client_id          = "...."
  client_secret      = "...."
  tenant_id          = "...."
} 
````

Options you have when passing version values in the provider code block:
* ``>= 2.54.0:`` Greater than or equal to the version.
* ``= 2.54.0:`` Equal to the version.
* `` != 2.54.0:`` Not equal to the version.
* ``<= 2.54.0:`` Less than or equal to the version.
* ``~> 2.54.0:`` This one is funky. It means any version in the 2.54.X range. It will always look for the rightmost version increment.
* ``>= 2.46, <= 2.54:`` Any version between 2.46 and 2.54, inclusive.


Fature block - control some resource

````
 Configure the Microsoft Azure Provider
Terraform {
  required_version = ">= 1.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "2.54.0"
    }
  }  
}

provider "azurerm" {
  features {}
}

provider "azurerm" {
  features {}
  alias = "nonprod_01_subscription"
}

# To Create Resource Group in specific subscription
resource "azurerm_resource_group" "example" {
  provider = azurerm.nonprod_01_subscription
  name     = "example-resources"
  location = "West Europe"
}
````

Define multiple different providers in the Terraform configuration file.
````
terraform {
  required_version = ">= 1.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "2.54.0"
    }

    random = {
      source  = "hashicorp/random"
      version = "3.1.0"
    }
  }
}

# Configure the Microsoft Azure Provider
provider "azurerm" {
  features {}
}

# Configure the Random Provider
provider "random" {}
resource "random_integer" "rand" {
  min = 1
  max = 50
}

resource "azurerm_resource_group" "examples" {
  name     = "example1-resources-${random_integer.rand.result}"
  location = "West Europe"
}
````
````
main.tf:
provider "docker" {} 
resources "docker_image" "terraform_centos" {
  name = "centos:7"
  keep_localy = true
} 
resources "docker_container" "centos" {
  image = docker_image.terraform_centos.latest
  name = "terraform_centos" 
  start = true
  command = ["/bin/sleep", "500"] 
} 

terraform apply
terraform state list
terraform state show docker_container.centos
docker ps
terraform state rm docker_container.centos
terraform destroy #not remove centos because are unregister
docker ps
````
