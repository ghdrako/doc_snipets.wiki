* https://betterstack.com/community/guides/logging/how-to-manage-log-files-with-logrotate-on-ubuntu-20-04/


without root

1. create /home/user/logrotate folder
```
   mkdir /home/user/logrotate
```
2. create ``/home/user/logrotate/my.conf`` configuration file with logrotate directive as you need
3. create ``/home/user/logrotate/cronjob`` to run ``logrotate`` every day at 2:30 AM (this is an example)
```
  30 2 * * * /usr/sbin/logrotate -s /home/user/logrotate/status /home/user/logrotate/my.conf > /dev/null 2>&1
```
4. check your configuration file syntax:
```
  logrotate -d /home/user/logrotate/my.conf
```
5. configure crontab to run logrotate (Warning: This removes existing entries in your crontab. Use ``crontab -e`` to manually add the line from step 3 to an existing crontab):
```
  crontab /home/user/logrotate/cronjob 
```