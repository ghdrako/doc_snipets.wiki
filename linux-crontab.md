* https://crontab.guru/
* https://crontab.guru/every-1-minute

Check Cron Daemon Status
```
sudo systemctl status cron
sudo systemctl status crond
```
Simulate cron’s environment by clearing your environment variables
```
env -i /bin/bash --noprofile --norc -c "/path/to/your_script.sh"
```
Redirect Output and Errors
```
*/10 * * * * /path/to/your_script.sh >> /path/to/log_$(date +'\%Y-\%m-\%d').log 2>&1
```

Check the Cron Logs
```
/var/log/cron  # redhat
```