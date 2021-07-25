### WSL2
WSL 2 uses the Windows Host Compute Service, an API built on Hyper-V and exposed by enabling the Virtual Machine Platform in Windows 10.

WSL 2 defines a lightweight Linux environment through a series of API calls to the Host Compute Service, including attaching virtual file systems and virtual network adapters.
```
$ lshw  # view the virtual file systems and network adapters in WSL 2
```
The Linux kernel in WSL 2 is a slightly modified Linux kernel optimized to run in the Hyper-V-based WSL 2 environment.


### Enable WSL2
```
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux -NoRestart
Restart-Computer
wsl --set-default-version 2

```

### Install from powershell

```
wsl.exe --install # enable WSL 2 by default, update the WSL 2 kernel, and install GUI support on eligible versions of Windows 10.
```
https://dockr.ly/docker-for-windows.

```
Install-Module -Name DockerMsftProvider -Repository PSGallery -Force
Install-Package -Name docker -ProviderName DockerMsftProvider
Restart-Computer -Force
```



### Update 
```
Install-Package -Name docker -ProviderName DockerMsftProvider -Update 
```

***

```
wsl --list --online  # list avaliable distributions
wsl --install -d Ubuntu-16.04 
```
```
Set-VMProcessor -VMName "Virtual Machine Name" -ExposeVirtualizationExtensions $true
```
WSL distros can also be installed directly from a root file system tar file.

Ubuntu publishes rootfs tarballs for WSL on their cloud image server at https://cloud-images.ubuntu.com/ organized by release code name

```
wsl.exe --import <name for distro> <location to unpack rootfs> <location of rootfs> [optionally: --version <version of WSL to install in>]
wsl.exe --import UbuntuGroovy-2 C:\WSL\Ubuntu-Groovy-2 $HOME\Downloads\groovy-server-cloudimg-amd64-wsl.rootfs.tar.gz --version 2
```
It is possible to install the same rootfs under different distro names to have multiple distros for different purposes. 


Installing a rootfs using wsl.exe --import must launch the distro from PowerShell (no icon in Start Menu):
```
wsl.exe -d <name for distro>
```
you launch the distribution as root
```
adduser akepka
usermod -aG sudo akepka
su akepka
```

```
wsl.exe -d <distro name> -u akepka
```

### Managing WSL Distros
```
# List distro
wsl --list --verbose --all
wsl --list –running
# Run distro
wsl                                # lunch default distro
wsl --distribution Ubuntu-20.04    # lunch specific distro
wsl.exe --distribution Ubuntu-20.04 --user root
wsl.exe --distribution Ubuntu-20.04 --user akepka
# Set default distro
wsl.exe --set-default Ubuntu-20.04 # set specific distro as default
# Execute command in distro
wsl.exe --exec <command to run>   # exec command in distribution
wsl.exe --exec echo 'hello world'
wsl.exe --distribution Ubuntu-20.04 --exec cat /etc/os-release
wsl.exe --distribution Ubuntu-20.04 --user root --exec whoami
# Shutdown
wsl.exe --shutdown
# Terminating
wsl.exe –terminate <name of distribution>
wsl.exe --terminate Ubuntu-20.04
# Convert distro to version
wsl.exe --set-version <name of distribution> <version number>
wsl.exe --set-version Ubuntu-20.04 1
wsl.exe --set-version Ubuntu-20.04 2
# Export/Buckup
wsl.exe --export <name of distribution> <filename of exported image>
wsl.exe --export Ubuntu-20.04 C:\WSL\ubuntu-focal-backup.tar.gz
# Import
wsl.exe --import <name of imported distro> <location to store unpacked file system> <filename of exported image> --version <1 or 2>
wsl.exe --import Ubuntu-Groovy C:\WSL\Ubuntu-Groovy\ C:\Users\Hayden\Downloads\groovy-server-cloudimg-amd64-wsl.rootfs.tar.gz --version 2
```
### Duplicate Distros
```
# 1 Export
wsl.exe --export Ubuntu-20.04 C:\WSL\ubuntu-focal-backup.tar.gz
# 2 Import under a new distro name
wsl.exe --import Ubuntu-20.04-2 C:\WSL\Ubuntu-20.04-2\ C:\WSL\ubuntu-focal-backup.tar.gz --version 2
```
### Remove distro from Store (PowerShell)
```
Get-AppxPackage -Name "*<distroname>*" | Select PackageFamilyName
Get-AppxPackage -Name "*ubuntu*" | Select PackageFullName
Remove-AppxPackage -Package <PackageFullName>
Remove-AppxPackage -Package "CanonicalGroupLimited.UbuntuonWindows_2004.2020.424.0_x64__79rhkp1fndgsc"
```
### Uninstall Distros Installed Using wsl.exe --import
```
```
### WSL Tooling
%SystemRoot%\system32\lxss\contains:
* LxssManager.dll – Services for managing the WSL environment
* LxssManagerProxyStub.dll – An initial stub for loading LxssManager.dll later in the boot process
* tools/ – A folder containing several other tools
  * bsdtar – The utility for converting WSL installations to and from tar.gz balls
  * ext4.vhdx.gz – A preformatted blank ext4 file system
  * init – The WSL 2 init process, which operates as PID 1 on WSL 2 containers
  * initrd.img – The initial RAM disk loaded by the WSL 2 kernel as part of the “boot” process
  * kernel – The WSL 2 Linux kernel
  * license – A copy of the GNU General Public License 2 covering the Linux kernel
* lib/ – A folder containing several libraries 
  * wslclient.dll – A new library in builds 19555+ used to consolidate the functionality of wsl.exe, bash.exe, wslhost.exe, wslconfig.exe, and LxssManager.dll into a single library
  * wslhost.exe – A tool used to maintain Windows interoperability for background tasks on WSL 1 compute functionalities.
  * libdxcore.so, libd3d12.so, libd3d12core.so, libdirectml.so, and related libraries provide support for DirectX-powered Direct3D GPU acceleration and DirectML machine learning.

%SystemRoot%\system32\lxss\lib is linked into place inside WSL distros at /usr/lib/wsl/lib/

### Set up TLS in communication
```
$ipAddress = '<vm-ip-address>'

mkdir -p C:\certs\client

docker container run --rm `
 --env SERVER_NAME=$(hostname) `
 --env IP_ADDRESSES=127.0.0.1,$ipAddress `
 --volume 'C:\ProgramData\docker:C:\ProgramData\docker' `
 --volume 'C:\certs\client:C:\Users\ContainerAdministrator\.docker' `
 dockeronwindows/ch01-dockertls:2e

Restart-Service docker
```
Configured the Docker Engine API to allow only secure remote connections and will also have created the certificates that the client needs to use to connect. Copy these certificates from **C:\certs\client** on the VM onto the machine where you want to use the Docker client.

On the client machine - set environment variables to point the Docker client to use a remote Docker service.
```
$ipAddress = '<vm-ip-address>'

$env:DOCKER_HOST='tcp://$($ipAddress):2376'
$env:DOCKER_TLS_VERIFY='1'
$env:DOCKER_CERT_PATH='C:\certs\client'  # cert coping form serwer
```
### Change location docker desktop disk image
The WSL 2 docker-desktop-data vm disk image would normally reside in: %USERPROFILE%\AppData\Local\Docker\wsl\data\ext4.vhdx

```
wsl --shutdown
wsl --list -v
wsl --export docker-desktop-data "D:\Docker\wsl\data\docker-desktop-data.tar"
wsl --unregister docker-desktop-data  # remove ext4.vhdx in current location
mkdir "D:\Docker\wsl\data"
wsl --import docker-desktop-data "D:\Docker\wsl\data" "D:\Docker\wsl\data\docker-desktop-data.tar" --version 2
wsl --start
del "D:\Docker\wsl\data" "D:\Docker\wsl\data\docker-desktop-data.tar"
```
