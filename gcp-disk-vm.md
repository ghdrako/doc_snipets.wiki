### Detachin disk from vm
```
sudo umount /dev/disk/by-id/google-DEVICE_NAME

gcloud compute instances detach-disk my-instance --disk=my-disk
# or
gcloud compute instances detach-disk my-instance --device-name=my-device

gcloud compute disks delete my-disk --zone=us-east1-a



```
