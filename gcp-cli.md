```
gcloud init
```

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
gcloud compute addresses list

```