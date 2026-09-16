---
tags:
  - cloud
  - gcp
---

# GCP google sdk redhat

* https://www.servertribe.com/attune-hub/install-google-cloud-sdk-on-red-hat-fedora-centos/
* https://cloud.google.com/sdk/docs/release-notes

```
sudo tee -a /etc/yum.repos.d/google-cloud-sdk.repo << EOM
[google-cloud-sdk]
name=Google Cloud SDK
baseurl=https://packages.cloud.google.com/yum/repos/cloud-sdk-el7-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=0
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg
       https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOM
```

```
sudo yum repolist
sudo yum install google-cloud-sdk
```

```
gcloud init
```