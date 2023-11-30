#### ``fdisk``
command-line utility that’s used to partition disks.  It allows us
to create and modify partition tables, enabling administrators to organize storage space as required. `` fdisk`` can create different types of partitions, including primary, logical, and extended partitions. Additionally, it can be used to change the partition size, delete partitions, and modify partition types. 

List partition
```
fdisk -l 
```

#### ``lsblk``
list all the available block
devices, including hard drives, USB devices, and CD-ROM drives. This utility is useful in identifying
the storage devices attached to the system, and the details of each block device. The output of lsblk
provides critical information about the block devices, such as the device name, the size, the filesystem
type, and the mount point. 

#### ``df`` 
df(Disk Free) utility is a command-line tool that displays the disk space used and available in
filesystems on Linux systems. This tool is important in monitoring filesystem usage, identifying storage
space consumption patterns, and making decisions on how to allocate storage space efficiently.

``-h`` option to display the output in a human-readable format, making it easier to understand the disk
space usage. The output shows the total size of the filesystem, the amount of space used, the available
space, the percentage of space used, and the mount point. 

The df utility provides a detailed report on the filesystem usage, including the filesystem type, the total size,
the used space, the available space, and the percentage of the disk space used.

#### ``du``
determine the
amount of space used by specific directories and files. With du, administrators can identify files or
directories that are consuming too much space and decide whether to delete, archive, or move them to
another filesystem. The du utility also displays the amount of space used by each subdirectory, enabling
administrators to pinpoint storage hogs quickly

#### Finding large files in a directory
```
du -a | sort -rn | head –n 10  # identify the 10 largest files in the directory
```

mkfs, mke2fs, fdformat