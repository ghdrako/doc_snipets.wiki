### Task 1. Create the configuration files
1. In Cloud Shell, create your Terraform configuration files and a directory structure that resembles the following:
```
main.tf
variables.tf
modules/
└── instances
    ├── instances.tf
    ├── outputs.tf
    └── variables.tf
└── storage
    ├── storage.tf
    ├── outputs.tf
    └── variables.tf
```

```
touch main.tf variables.tf
mkdir -p modules/instances
mkdir -p modules/storage
touch modules/instances/instances.tf
touch modules/instances/outputs.tf
touch modules/instances/variables.tf
touch modules/storage/storage.tf
touch modules/storage/outputs.tf
touch modules/storage/variables.tf
```

2. Fill out the variables.tf files in the root directory and within the modules. Add three variables to each file: region, zone, and project_id. For their default values, use us-central1, us-central1-a, and your Google Cloud Project ID.

```
variables.tf:

variable "region" {
  type    = string
  default = "us-central1"
}

variable "project_id" {
  type    = string
  default = "????"
}

variable "zone" {
  type    = string
  default = "us-central1-a"
}
```
3. Add the Terraform block and the [Google Provider](https://registry.terraform.io/providers/hashicorp/google/latest/docs) to the main.tf file. Verify the zone argument is added along with the project and region arguments in the Google Provider block.
```
main.tf:

terraform {
  required_providers {
    google = {
      source = "hashicorp/google"
      version = "3.55.0"
    }
  }
}

provider "google" {
  project     = var.project_id
  region      = var.region
  zone        = var.zone 
}
```
4 Initialize Terraform.
```
terraform init
```

### Task 2. Import infrastructure
1. In the Google Cloud Console, on the Navigation menu, click Compute Engine > VM Instances. Two instances named tf-instance-1 and tf-instance-2 have already been created for you.

2. [Import](https://www.terraform.io/docs/cli/commands/import.html#example-import-into-module) the existing instances into the instances module. To do this, you will need to follow these steps:
  * First, add the module reference into the main.tf file then re-initialize Terraform.
```
main.tf:
module "instances" {
  source     = "./modules/instances"
}
```
  * Next, write the [resource configurations](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/compute_instance) in the instances.tf file to match the pre-existing instances.

    Name your instances tf-instance-1 and tf-instance-2.
    For the purposes of this lab, the resource configuration should be as minimal as possible. To accomplish this, you will only need to include the following additional arguments in your configuration: ```machine_type, boot_disk, network_interface, metadata_startup_script, and allow_stopping_for_update```. For the last two arguments, use the following configuration as this will ensure you won't need to recreate it:
```
metadata_startup_script = <<-EOT
        #!/bin/bash
    EOT
allow_stopping_for_update = true
```

```
modules/instances/instances.tf:

resource "google_compute_instance" "tf-instance-1" {
  name         = "tf-instance-1"
  machine_type = "n1-standard-1"
  zone         = var.zone
  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-10"
    }
  }
  network_interface {
     network = "default"
  }
  metadata_startup_script = <<-EOT
        #!/bin/bash
    EOT
  allow_stopping_for_update = true
}

resource "google_compute_instance" "tf-instance-2" {
  name         = "tf-instance-2"
  machine_type = "n1-standard-1"
  zone         = var.zone
  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-10"
    }
  }
  network_interface {
    network = "default"
  }
  metadata_startup_script = <<-EOT
        #!/bin/bash
    EOT
  allow_stopping_for_update = true
}
```

* Once you have written the resource configurations within the module, use the terraform import command to import them into your instances module.
```
terraform import module.instances.google_compute_instance.tf-instance-1 <Instance ID - 1>
terraform import module.instances.google_compute_instance.tf-instance-2 <Instance ID - 2>
```

3. Apply your changes. Note that since you did not fill out all of the arguments in the entire configuration, the apply will update the instances in-place. This is fine for lab purposes, but in a production environment, you should make sure to fill out all of the arguments correctly before importing.

```
terraform plan
terraform apply
```


### Task 3. Configure a remote backend
1. Create a [Cloud Storage bucket resource](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/storage_bucket) inside the storage module. For the bucket name, use . For the rest of the arguments, you can simply use:
```
    location = "US"
    force_destroy = true
    uniform_bucket_level_access = true
```
Note: You can optionally add output values inside of the outputs.tf file. 

```
modules/storage/storage.tf:

resource "google_storage_bucket" "storage-bucket" {
  name          = var.project_id
  location      = "US"
  force_destroy = true
  uniform_bucket_level_access = true
}

```

2. Add a local backend to your main.tf file:
```
main.tf:

terraform {
  backend "local" {
    path = "terraform/state/terraform.tfstate"
  }
}
```
3. Configure this storage bucket as the [remote backend](https://www.terraform.io/docs/language/settings/backends/gcs.html) inside the main.tf file. Be sure to use the prefix terraform/state so it can be graded successfully.
```
main.tf:

terraform {
  backend "gcs" {
    bucket  = "<FILL IN PROJECT ID>"
 prefix  = "terraform/state"
  }

```

4. If you've written the configuration correctly, upon init, Terraform will ask whether you want to copy the existing state data to the new backend. Type yes at the prompt.
```
terraform init
```

### Task 4. Modify and update infrastructure
* Navigate to the instances module and modify the ``tf-instance-1`` resource to use an ``n1-standard-2`` machine type.
* Modify the ``tf-instance-2`` resource to use an ``n1-standard-2`` machine type.
* Add a third instance resource and name it . For this third resource, use an ``n1-standard-2`` machine type.
* Initialize Terraform and apply your changes.




