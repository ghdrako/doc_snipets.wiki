---
tags:
  - internals
  - linux
  - storage
  - sysadmin
---

# Linux lvm logical volume manager

```
pvdisplay --maps --foreign --readonly

vgdisplay

pvs
```

###W weryfikacja czy jest LVM
```
lvs
lvdisplay
lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL,TYPE
mount | grep /u01  # jesli wyswietli cos takiego -> /dev/mapper/vg_oracle-lv_u01 on /u01 type ext4 (...)  /dev/mapper/... oznacza, że to LVM. (dokładnie: dm = device-mapper, używany przez LVM).
```
#### lvextend - rozszerzenie filesystemu 
```
lvextend -L +100G /dev/mapper/vg_oracle-lv_u01  # Zwiększ wolumen logiczny o 100GB
resize2fs /dev/mapper/vg_oracle-lv_u01          # Rozszerz system plików (ext4)
xfs_growfs /u01                                 # Rozszerz w przypadku xfs-a
```