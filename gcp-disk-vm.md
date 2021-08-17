https://cloud.google.com/compute/docs/disks/

### Detach and remove disk from vm
```
gcloud compute disks list

gcloud compute disks describe my-disk --zone=us-east1-a

sudo umount /dev/disk/by-id/google-DEVICE_NAME

gcloud compute instances detach-disk my-instance --disk=my-disk
# or
gcloud compute instances detach-disk my-instance --device-name=my-device

gcloud compute disks delete my-disk --zone=us-east1-a

```

### Create and mout disk
```
gcloud compute disks create my-disk-1 my-disk-2 --zone=us-east1-a


```