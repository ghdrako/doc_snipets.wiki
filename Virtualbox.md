VirtualBox

### Commands
```
VBoxManage list
VBoxManage list runningvms
VBoxManage startvm <id>
VBoxManage startvm <id> --type headless
VBoxManage controlvm <id> stop

# Change relative VM time
VBoxManage modifyvm <id> -biossystemtimeoffset <offset in [ms]>

# Interrupt network
VBoxManage controlvm <id> setlinkstate1 off
```
Note: the difference of ``controlvm vs modifyvm`` is that the first one is for running machines. They both have the same parameter syntax, but controlvm doesn’t support all of them.


### Network
* https://www.nakivo.com/blog/virtualbox-network-setting-guide/

 
 Typ   | VM<->VM | VM->Host | VM<-Host | VM->LAN | VM<-LAN
--- | ------- | -------- | -------- | ------- | -------
Not  attached | - | - | - | - | -
NAT | - | + | Port Forward | + | Port Forward
NAT Network | + | + | Port Forward | + | Port Forward
Bridge | + | + | + | + | +
Internal Network | + | - | - | - | -
Host-only  | + | + | + | - | -


#### Not attached 
Emulate network connection is missing, much like when you unplug the Ethernet network cable when using a physical network adapter. This mode can be useful for testing. For example, you can enable this network mode for a short time to emulate unplugging the cable. When you disable the Not Attached mode by switching to another network mode, the network connection becomes available again. You can also check whether a DHCP client obtains the IP address correctly, whether the appropriate application can resume downloading after link interruption or packet loss, and so on.

#### NAT
This network mode is enabled for a virtual network adapter by default. A guest operating system on a VM can access hosts in a physical local area network (LAN) by using a virtual NAT (Network Address Translation) device. External networks, including the internet, are accessible from a guest OS. A guest machine is not accessible from a host machine, or from other machines in the network when the NAT mode is used for VirtualBox networking. This default network mode is sufficient for users who wish to use a VM just for internet access, for example.


#### Shared folders
potrzebne Guest Addition 
W konfiguracji vm-ki w udostepnione foldery