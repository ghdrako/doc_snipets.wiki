---
tags:
  - linux
  - sysadmin
---

# Linux snap

Default place to store snap install files
```
/var/lib/snapd/snaps
```
```
# install snap tool:
yum install snapd -y
systemctl enable --now snapd.socket
ln -s /var/lib/snapd/snap /snap
# install Visual Studio Code through Snap:
 snap install code --classic
```
Start vscode: snap run code
```
snap run code
```