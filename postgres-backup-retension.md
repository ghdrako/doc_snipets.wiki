A sample script to remove your backups based on retention:
```
 #!/bin/bashfind /var/backups/basebackup -type f -mtime +30 -print0 | xargs -0 -r /bin/rmfind /var/backups/wal -type f -mtime +7 -print0 | xargs -0 -r /bin/rm
```