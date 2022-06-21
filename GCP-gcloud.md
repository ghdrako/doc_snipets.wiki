```
gcloud init
gcloud config configurations list
gcloud config configurations create dev
gcloud config configurations activate dev
gcloud config set core/account user2@example.com
gcloud auth login                                      # creates the default configuration if it does not exist
```
### Config
```
~/.config/gcloud/configurations # linux
C:\Users\username\AppData\Roaming\gcloud\configurations # Windows

C:\Users\username\AppData\Roaming\gcloud\active_config # active configuration is stored in this file

copy config_default config_dev
gcloud compute instances list --configuration=dev

set CLOUDSDK_ACTIVE_CONFIG_NAME=dev
gcloud auth list                             # list the Google accounts that have been authorized
gcloud config set project development-123456 # set the project for the current configuration
gcloud config get-value project
gcloud config set compute/region us-east4    # set the region for the current configuration
gcloud config get-value compute/region
gcloud config set compute/zone us-east4-c    # set the zone for the current configuration
gcloud config get-value compute/zone
```