---
tags:
  - infrastructure
  - virtualization
---

# Virtualbox

VirtualBox
* https://www.virtualbox.org/manual/

* https://kdrozd.pl/slow-virtualbox-virtual-machine/

VirtualBox since 6.1.x now requires VT-x/AMD-v to be available for all VMs, whether 32bit, 64bit, single or multiple vCPU and so on.
VirtualBox requires hardware support for virtualization (Intel VT-x or AMD-v) in order to run certain categories of VM. This includes all 64bit VMs, and all VMs which use >1 CPU core. 

Credential Guard - virtualizes the LSA to isolate security operations (opposed to credentials being stored in process memory like in traditional LSA). To make use of this, you must enable the Hyper-V Hypervisor, which always conflicts with VirtualBox. 
```
 \HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\CredentialGuard\Enabled set to 0
```
```
\HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Hypervisor, click on HypervisorLaunchType and set value to 0
```

Aby sprawdzić, czy CG jest włączony, należy uruchomić aplet "Informacje o systemie"

Aby sprawdzic czy jest w trybie Native API najechac na dole w VBox na ikone zielonego zolwia. Jesli ikona jest zielona to znaczy ze nie wykorzystuje akceleracji sprzetowej - wolno. Jak jest wyszarzony (cpu virtualization is working.) to jest wsparcie sprzetowe - szybko

The green turtle means fallback to a slower, emulated mode.

### Commands
#### List VMs
```
VBoxManage list vms
VBoxManage list runningvms
```
#### Start VM
```
VBoxManage startvm  <uuid|vmname>...
                    [--type gui|sdl|headless|separate]
                    [-E|--putenv <NAME>[=<VALUE>]]
```
```
VBoxManage startvm "ubuntu22"
VBoxManage startvm "Trusty Tahr Clean Copy" --type gui
VBoxManage startvm <id>
VBoxManage startvm <id> --type headless # VBoxHeadless --startvm <uuid|name>
```
#### Stop VM
```
VBoxManage controlvm  <uuid|vmname>
                      pause|resume|reset|poweroff|savestate|
```
```
VBoxManage controlvm "ubuntu22" poweroff
VBoxManage controlvm "Trusty Tahr Clean Copy" savestate
VBoxManage controlvm <id> stop
```
#### Create VM
```
VBoxManage createvm  --name <name>
                     [--groups <group>, ...]
                     [--ostype <ostype>]
                     [--register]
                     [--basefolder <path>]
                     [--uuid <uuid>]
                     [--default]
```

#### Cloning VM
Uwaga - beda mialy taki sam MAC adres po sklonowaniu - trzeba zmienic bo dostana tego samego ip !!!!


#### Konwersja dysków wirtualnych
```
VBoxManage clonemedium disk source.vdi destination.vhd --format VHD

```

#### Change relative VM time
```
VBoxManage modifyvm <id> -biossystemtimeoffset <offset in [ms]>
```
#### Interrupt network
```
VBoxManage controlvm <id> setlinkstate1 off
```
Note: the difference of ``controlvm vs modifyvm`` is that the first one is for running machines. They both have the same parameter syntax, but controlvm doesn’t support all of them.


#### Creating Additional Virtual Disks
VMDK, VDI, VHD, and HDD disks types
```
$ VBoxManage createhd --filename asm1.vdi --size 4096 --format VDI --variant Fixed 0%...10%...20%...30%...40%...50%...60%...70%...80%...90%...100% Disk image created. UUID: 1e2ab785-7687-42a5-bfd9-28962820f0eb In
```

#### Provisioning/Sharing a Disk with Another VM
One of the caveats about a shareable disk is that the virtual disk must be created as a fixed size disk in which the disk file fully consumes the allocated space at the time of creation.

```

$ VBoxManage modifyhd asm1.vdi --type shareable

$ VBoxManage --help modifyhd To
```
#### Snapshots
```
$ vboxmanage snapshot den00 take "CLI Snapshot" --description "Snapshot was taken via CLI" 0%...10%...20%...30%...40%...50%...60%...70%...80%...90%...100%
$ vboxmanage snapshot den00 list

$ vboxmanage --help snapshot

```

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

* Wirtualna maszyna korzysta z wirtualnego routera VirtualBox, który maskuje jej adres IP. Z punktu widzenia sieci zewnętrznej cała komunikacja odbywa się przez adres IP hosta.
* Dobra izolacja – VM nie jest bezpośrednio widoczna w sieci lokalnej.
* Trudniejszy dostęp do VM z zewnątrz (np. SSH lub serwer na VM wymaga przekierowania portów w VirtualBox).
* Wolniejsze niż Bridge w przypadku dużej ilości ruchu sieciowego.
Zastosowanie:
* Testowanie aplikacji, które nie wymagają dostępu z zewnątrz.
* Symulacja sieci, gdzie VM potrzebuje jedynie dostępu do internetu.


#### Bridge
With bridged networking, VirtualBox uses a device driver on your host system that filters data from your physical network adapter. This driver is therefore called a "net filter" driver. This allows VirtualBox to intercept data from the physical network and inject data into it, effectively creating a new network interface in software. When a guest is using such a new software interface, it looks to the host system as though the guest were physically connected to the interface using a network cable: the host can send data to the guest through that interface and receive data from it. This means that you can set up routing or bridging between the guest and the rest of your network.

Bridged Adapter will get its IP from your router.  Virtualki sa widziane z zewnatrz

* Wirtualna maszyna łączy się bezpośrednio z siecią lokalną za pośrednictwem karty sieciowej hosta. VM uzyskuje własny adres IP w tej samej sieci co host.
* Wirtualna maszyna jest widoczna w sieci lokalnej jako oddzielne urządzenie.
* Pełny dostęp do i z VM – możesz używać jej jak fizycznego komputera w sieci (np. działa dostęp zdalny, serwery itp.).
* Mniejsza izolacja – VM jest częścią sieci lokalnej, co może stanowić ryzyko bezpieczeństwa.
* Wymaga poprawnie skonfigurowanej sieci na hoście.
Zastosowanie:
* Scenariusze, gdzie VM musi komunikować się z innymi urządzeniami w sieci (np. serwery testowe, aplikacje sieciowe).

#### Nat Network
Nalerzy stworzyc osobno siec typu Nat Network i podpiac virtualki jako nat network do tej sieci. Virtualki beda sie wzajemnie widzialy i bedzie dostep do internetu jako Port Forward czyli bezpiecznie. Virtualki nie beda widzane z internetu.

* Tworzysz wspólną sieć NAT w VirtualBox, która może łączyć wiele maszyn wirtualnych. Maszyny w tej sieci komunikują się ze sobą bez potrzeby dodatkowego ustawiania reguł.
* Wszystkie maszyny w NAT Network korzystają z tego samego wirtualnego routera VirtualBox, a ich ruch wychodzi do internetu przez adres IP hosta (tak jak w NAT).
* Wspólna sieć: Maszyny mogą komunikować się ze sobą bez dodatkowych konfiguracji.
* Przekierowanie portów: Możesz ręcznie skonfigurować przekierowanie portów na poziomie sieci NAT (np. dostęp do serwera na konkretnej VM z hosta).
* Dostęp do internetu: Maszyny mają dostęp do internetu przez NAT hosta.
* Izolacja od sieci lokalnej: Maszyny wirtualne są odizolowane od fizycznej sieci lokalnej (LAN).
Zalety:
* Wiele VM w jednej sieci NAT może się komunikować.
* Izolacja od sieci fizycznej – większe bezpieczeństwo.
* Dobre rozwiązanie dla symulacji małych, wewnętrznych sieci.
Wady:
* Brak bezpośredniej widoczności w sieci fizycznej.
* Dostęp do maszyn z zewnątrz wymaga konfiguracji przekierowania portów.

#### Shared folders
potrzebne Guest Addition 
W konfiguracji vm-ki w udostepnione foldery


Foldery maszyny i zaznaczyc Automatyczne montowanie i Ustaw na stale

```
Take effect after reboot or logout
sudo adduser $USER vboxsf
# On Suse it's 
sudo usermod --append --groups vboxsf $USER
```

* https://medium.com/rahasak/boot2docker-vm-configs-b243207b0cd0

#### View configs
```
VBoxManage showvminfo "boot2docker-vm"
```

#### Enabling DNS proxy in NAT mode
By default boot2docker cannot access host file(/etc/hosts) configurations in host machine, to enable this following command can be used
```
VBoxManage modifyvm "boot2docker-vm" - natdnshostresolver1 on
```
#### Port forwarding
Incoming traffic for host machine tcp/udp ports can be forward to vm port by following command
```
# tcp rule
VBoxManage controlvm "boot2docker-vm" --natpf1 "tcp-port7070,tcp,,7070,,7070";
# udp rule
VBoxManage modifyvm "boot2docker-vm" --natpf1 "udp-port9090,udp,,9090,,9090";
# delete rule
VBoxManage modifyvm "boot2docker-vm" --natpf1 delete "tcp-port7070"
```

#### Connect to boot2docker
We can connects to boot2docker vm via ssh
```
boot2docker ssh
```
#### Config file
Boot2docker config file uses as the docker config
```
/var/lib/boot2docker/profile
```
Following is an example config file content, in here I have defined two configurations(disable tls and define insecure registry)

#### Disable TLS
By default docker runs with TLS enable. To disable it add following content to boot2docker profile. More info
```
DOCKER_TLS=no
```
#### Insecure registry
Docker default supports for secure registries with TLS enable, to have insecure registries following content need to be added to boot2docker config file
```
EXTRA_ARGS=" --insecure-registry=10.4.1.110"
```
#### Increase boot2docker vm size
boot2docker space and memory information can be defined in boot2docker profile at `~/.boot2docker/profile`
```
# vm disk image size in MB (60GB)
DiskSize = 61440
# vm memory size in MB(6GB)
Memory = 6144
To apply this configuration boot2docker need to be reinitialize.
# destroy running boot2docker
boot2docker stop
boot2docker destroy
# reinitialize
boot2docker init
boot2docker start
```
#### New configuration can be viewed from boot2docker
```
# connect to boot2docker
boot2docker ssh
# memory info
cat /proc/meminfo
```

#### Wylaczenie  Hyper-V
* https://forums.virtualbox.org/viewtopic.php?f=25&t=99390
1. Shut down all programs. You will have to shut down, unplug, and restart your host.
2. Look into [I have a 64bit host, but can't install 64bit guests](https://forums.virtualbox.org/viewtopic.php?f=1&t=62339), 2nd post, points 2 & 3 and ensure that none of these things are running:
Hypervisor protected Code Integrity (HVCI), also known as Memory Integrity (see fth0's post below)
DeviceGuard (See [InfoSecDr's post](https://forums.virtualbox.org/viewtopic.php?f=25&t=99390#p519261) below)
Memory Integrity (See [fth0's post](https://forums.virtualbox.org/viewtopic.php?f=25&t=99390#p528455) below)
Secure Core (See [Mpack's](https://forums.virtualbox.org/viewtopic.php?p=539641#p539641) post below)
CredentialGuard
Windows Defender's Core Isolation
3. Find the Command Prompt icon, right click it and choose Run As Administrator.
4. Enter this command:
```
bcdedit /set hypervisorlaunchtype off
```
Some report this command was needed also:

DISM /Online /Disable-Feature:Microsoft-Hyper-V

5. Enter this command:
```
shutdown -s -t 2
```
6. When the computer turns off, unplug it for 20 seconds. Then plug it in again and boot up again.


#### CredentialGuard
VBox nie pracuje stabilnie z hyper-v, którego wymaga CG. Sprawdzic czy VB dziala w trybie native API. Jesli dziala nie trzeba wylaczac CG.



### Tworzenie maszyny wirtualnej
#### OVA
W menu plik-->importuj urzadzenie wirtualne(import appliance)

### Errors
#### NtCreateFile (\Device\VBoxDrvStub) failed: 0xc0000034 STATUS_OBJECT_NAME_NOT_FOUND (0 retries) (rc=-101) where: supR3HardenedWinReSpawn what: 3 VERR_OPEN_FAILED (-101) – File/Device open failed. Driver is probably stuck stopping/starting.

To resolve this issue:
* Locate the VBoxSup.inf file. Usually found here: `C:\Program Files\Oracle\VirtualBox\drivers\vboxsup`
* Right-Click the `VBoxSup.inf` file and select [Install]
* Open a command prompt as Administrator and run the following command:
* `sc start vboxsup`
* Start your VM