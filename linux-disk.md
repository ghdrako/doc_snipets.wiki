### Prepping the disk for use
```
sudo fdisk -l #  display all attached disks and partitions
sudo fdisk /dev/sdb # initialize disk
sudo mkfs.xfs /dev/sdb1 # create the filesystem
sudo lsblk -f # List all block devices and filesystems
sudo blkid /dev/sdb1 #  display the UUID
sudo mkdir /opt/software # create dir to mount new partition
sudo mount /dev/sdb1 /opt/software
mount |grep sdb1
# Edit the /etc/fstab file to  make this mount permanent, which means that it will survive a system reboot.
UUID=ca2701e0-3e75-4930-b14e-d83e19a5cffb /opt/software xfs defaults 0 0
#  alter the permissions of /opt/software to allow users to access it or create subdirectories with appropriate permissions.