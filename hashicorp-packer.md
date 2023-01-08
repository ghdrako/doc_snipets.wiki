Hashicorp provides Packer to help you create immutable
infrastructure by baking configurations directly in your Virtual Machine image, rather
than the slow process of creating a Virtual Machine with a generic OS image and then
customizing it later.
Packer uses a staging Virtual Machine to customize the image. The following is the
process that Packer follows while building the custom image:
1. You start with a ``packer.json`` file to define the base image you want to start from and where you want to build the image. You also define the provisioner for building the custom image, such as Ansible, and specify what playbooks to use.
2. When you run a Packer build, Packer uses the details in the packer.json file to create a build VM from the base image, run the provisioner on it to customize it, turn off the build VM, take a snapshot, and save that as a disk image. It finally saves the image in an image repository.
3. You can then build the Virtual Machine from the custom image using Terraform or other tools.
