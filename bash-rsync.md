#### Syntax
The rsync utility expressions take the following form:
```
Local to Local:  rsync [OPTION]... [SRC]... DEST
Local to Remote: rsync [OPTION]... [SRC]... [USER@]HOST:DEST
Remote to Local: rsync [OPTION]... [USER@]HOST:SRC... [DEST]
```
* OPTION - The [rsync options](https://linux.die.net/man/1/rsync) .
* SRC - Source directory.
* DEST - Destination directory.
* USER - Remote username.
* HOST - Remote hostname or IP Address.

#### The most widely used options are:

* ``-a, --archive`` archive mode, which allows copying files recursively and it also preserves symbolic links, file permissions, user & group ownerships, and timestamps.
* ``z, --compress``. This option forces rsync to compresses the data as it is sent to the destination machine. Use this option only if the connection to the remote machine is slow.
* ``-P``, equivalent to --partial --progress. When this option is used, rsync shows a progress bar during the transfer and keeps the partially transferred files. It is useful when transferring large files over slow or unstable network connections.
* ``--delete``. When this option is used, rsync deletes extraneous files from the destination location. It is useful for mirroring.
* ``-q, --quiet``. Use this option if you want to suppress non-error messages.
* ``-e``. This option allows you to choose a different remote shell. By default, rsync is configured to use ssh.

#### Copy/Sync Files 
sync a single file on a local machine from one location to another location. Here in this example, a file name backup.tar needs to be copied or synced to /tmp/backups/ folder.
```
rsync -zvh backup.tar.gz /tmp/backups/
```

#### Copy/Sync a Directory on Local Computer
```
rsync -avzh /root/rpmpkgs /tmp/backups/
```

#### Copy/Sync Files and Directory to or From a Server
```
rsync -avzh /root/rpmpkgs root@192.168.0.141:/root/
```

#### Copy/Sync a Remote Directory to a Local Machine
```
rsync -avzh root@192.168.0.141:/root/rpmpkgs /tmp/myrpms
```

#### Rsync Over SSH
Copy a File from a Remote Server to a Local Server with SSH
```
rsync -avzhe ssh root@192.168.0.141:/root/anaconda-ks.cfg /tmp
```

Copy a File from a Local Server to a Remote Server with SSH
```
rsync -avzhe ssh backup.tar.gz root@192.168.0.141:/backups/
```

#### Show progress
```
rsync -avzhe ssh --progress /root/rpmpkgs root@192.168.0.141:/root/rpmpkgs
```

#### Use of –include and –exclude Options
```
rsync -avze ssh --include 'R*' --exclude '*' root@192.168.0.141:/var/lib/rpm/ /root/rpm
rsync -az --delete --exclude=.git --exclude=data source destination
```

####  Use of –delete Option
If a file or directory does not exist at the source, but already exists at the destination, you might want to delete that existing file/directory at the target while syncing.
```
rsync -avz --delete root@192.168.0.151:/var/lib/rpm/ /root/rpm/
```
