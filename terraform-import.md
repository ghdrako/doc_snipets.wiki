Resource:
* https://www.terraform.io/cli/commands/import#example-import-into-module

Terraform is able to import existing infrastructure. This allows you take resources you've created by some other means and bring it under Terraform management.

Bringing existing infrastructure under Terraform’s control involves five main steps:
* Identify the existing infrastructure to be imported.
* Import the infrastructure into your Terraform state.
* Write a Terraform configuration that matches that infrastructure.
* Review the Terraform plan to ensure that the configuration matches the expected state and infrastructure.
* Apply the configuration to update your Terraform state.





```
terraform import [options] ADDRESS ID
terraform import -var project=${PROJECT_ID} google_storage_bucket.media ${PROJECT_ID}-media
terraform import -var project=${PROJECT_ID} google_storage_bucket.source ${PROJECT_ID}-source
```
Import will find the existing resource from ``ID`` and import it into your Terraform state at the given ``ADDRESS``.

``ADDRESS`` must be a valid [resource address](https://www.terraform.io/cli/state/resource-addressing). Because any resource address is valid, the import command can import resources into modules as well as directly into the root of your state.

``ID`` is dependent on the resource type being imported

The current implementation of Terraform import can only import resources into the [state](https://www.terraform.io/language/state). It does not generate configuration. A future version of Terraform will also generate configuration.
Because of this, prior to running terraform import it is necessary to write manually a resource configuration block for the resource, to which the imported object will be mapped.

1. To import a resource, first write a resource block for it in your configuration, establishing the name by which it will be known to Terraform
```
resource "aws_instance" "example" {
  # ...instance configuration...
}
```
2. terraform import can be run to attach an existing instance to this resource configuration
```
terraform import aws_instance.example i-abcd1234
```
This command locates the AWS EC2 instance with ID i-abcd1234. Then it attaches the existing settings of the instance, as described by the EC2 API, to the name aws_instance.example of a module. In this example the module path implies that the root module is used. Finally, the mapping is saved in the Terraform state.


Import into Module -  import an AWS instance into the ``aws_instance`` resource named ``bar`` into a module named ``foo``
```
terraform import module.foo.aws_instance.bar i-abcd1234
```

Import into Resource configured with count
```
terraform import 'aws_instance.baz[0]' i-abcd1234
```

Import into Resource configured with for_each
```
terraform import 'aws_instance.baz["example"]' i-abcd1234 # linux
terraform import 'aws_instance.baz[\"example\"]' i-abcd1234 # powershell
```

Reverse enginiering steps in terraform:
1. Use the VMware MOB as a source of truth to get the point-in-time values of the VM object (https://<Vcenter FQDN>/mob).
2. Identify the key mandatory and optional objects for a typical VMware environment. These are key for our reverse-engineering approach.
3. Write an import logic script to programmatically fetch these object values from the MOB and create a file in a specified format (HCL or JSON) using these objects, which Terraform can understand.The file that is generated in this step is called a configuration file.
  * https://github.com/sumitbhatia1986/Terraform-VMware-ReverseEngineering/blob/main/MOB_walkthrough.py
4. Do a `terraform import` with the configuration file and validate if the import was successful.
5. After a successful import, perform a change on the VMware VM leveraging Terraform automation by changing one of the parameters in the configuration file.