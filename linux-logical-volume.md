### Implementing Logical Volumes
####  set up a logical volume from a raw disk (  convert a currently used disk to a logical volume cause lose all data)
```
lsblk # show avaliable disks
sudo pvcreate /dev/sdb # create the physical volume (PV), which is the basic block device onto which you’ll build logical volumes
sudo pvs # PV Show
