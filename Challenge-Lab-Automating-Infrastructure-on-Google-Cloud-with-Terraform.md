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

