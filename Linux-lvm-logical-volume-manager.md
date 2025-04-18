
pvdisplay --maps --foreign --readonly

vgdisplay

pvs

#### lvextend - rozszerzenie filesystemu 
```
lvextend -L +100G /dev/mapper/vg_oracle-lv_u01  # Zwiększ wolumen logiczny o 100GB
resize2fs /dev/mapper/vg_oracle-lv_u01          # Rozszerz system plików (ext4)
xfs_growfs /u01                                 # Rozszerz w przypadku xfs-a
```