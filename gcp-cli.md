```
gcloud init
```
### Project
```
gcloud projects list
gcloud config configurations list
gcloud config configurations activate [NAME]
```

```
gcloud config set project PROJECT
gcloud config set compute/zone europe-west3-c
gcloud config set compute/region europe-west3
gcloud config unset project
```

```
gcloud auth list
gcloud config set account `ACCOUNT`
```

```
gcloud --project something-staging-2587 compute ssh my_vm
gcloud compute instances list
gcloud compute addresses list
gcloud compute instances describe VM_NAME
gcloud compute instances start VM_NAME
gcloud compute instances stop VM_NAME
gcloud compute instances add-labels VM_NAME \
    --label=KEY=VALUE
gcloud compute ssh VM_NAME
gcloud compute scp LOCAL_FILE_PATH VM_NAME:REMOTE_DIRECTORY #  copy files to a VM
gcloud compute scp VM_NAME:REMOTE_DIRECTORY LOCAL_FILE_PATH #  copy files from a VM
gcloud compute project-info add-metadata VM_NAME \
    --metadata=KEY=VALUE,[KEY=VALUE]
gcloud compute instances add-metadata VM_NAME \
    --metadata=KEY=VALUE,[KEY=VALUE]
gcloud compute --help
gcloud compute instances --help
gcloud compute instances create --help

```
### GKE
```
gcloud --project something-staging-2587 container clusters list
gcloud container clusters describe [CLUSTER-NAME] \ --zone=[ZONE] | --region=[REGION] \ --format="get(privateClusterConfig.publicEndpoint)" # The correct (better) command to obtain the public endpoint: 
```