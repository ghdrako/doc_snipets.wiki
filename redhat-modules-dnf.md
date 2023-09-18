DNF is fully compatible with YUM and provides YUM-compatible command lines and APIs for extensions and plug-ins.
*https://dnf.readthedocs.io/en/latest/command_ref.html

#### Listing of avaliable modules
```
$ dnf module list

$ dnf module list | grep ruby
```
#### Enabling modules
```
$ dnf module enable NAME:STREAM
$ dnf module enable nodejs:8
```
Packages from enabled module streams can be then installed by the ``dnf install NAME`` command.

The command module install will install the default profile (set of packages). Once the stream is enabled, it’s also possible to install its RPM packages with usual dnf install. Stream packages would be prefered to base system packages.

#### Installing modules
```
$ dnf module install NAME
$ dnf module install NAME:STREAM
$ dnf module install NAME/PROFILE
$ dnf module install NAME:STREAM/PROFILE

$ dnf module install nodejs:8
$ dnf module install mongodb/client
```

#### Remove the module
```
$ sudo dnf module remove module-name
```

#### Switch to a different stream
```
$ sudo dnf module reset module-name
$ sudo dnf module enable module-name:stream
$ sudo dnf module install module-name:stream
$ sudo dnf distro-sync
```

```
sudo dnf module remove nodejs
sudo dnf module disable nodejs

sudo dnf module reset nodejs

sudo dnf module enable nodejs:14
sudo dnf module install nodejs:14
```