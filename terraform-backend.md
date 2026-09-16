---
tags:
  - devops
  - iac
  - terraform
---

# Terraform backend

### GCS
1. Create the bucket you’ll be storing the state in
```
REGION=us-west1
gsutil mb -p $(gcloud projects list --format="value(project_id)" --filter="yourprojectname") -l $REGION gs://name-of-bucket-to-store-state
```
2. Enable object versioning to avoid any corruption with your state file
```
gsutil versioning set on gs://name-of-bucket-to-store-state
```
3. create a backend.tfvars
```
cho -e "bucket         = \"$(gsutil ls | grep yourprojectname | awk -F '[/:]' '{print $4}')"\" | tee backend.tfvars
echo -e "prefix         = \"terraform/state\"" | tee -a backend.tfvars
```
4. Add this block to your terraform code
```
terraform {
  backend "gcs" {}
}
```
5. Use backend
```
terraform init -backend-config backend.tfvar
```