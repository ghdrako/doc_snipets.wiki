### Commands
```
/etc/cron.allow # allow cron jobs to be added for users
echo akepka >> /etc/cron.allow # as root

/etc/cron.d/cron.deny # denied access to cron job access by entering their usernames in the file

# Check cron service on Linux system
sudo systemctl status cron.service

crontab -e              # edits crontab entries to add, delete, or edit cron jobs
crontab -l              # list all the cron jobs for the current user.
crontab -u username -l # list another user's crons.
crontab -u username -e # edit another user's crons.

```
#### Syntax
```
*   *   *   *   *  sh /path/to/script/script.sh
|   |   |   |   |              |
|   |   |   |   |      Command or Script to Execute        
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   | Day of the Week(0-6)
|   |   |   |
|   |   | Month of the Year(1-12)
|   |   |
|   | Day of the Month(1-31)  
|   |
| Hour(0-23)  
|
Min(0-59)
```

```
00 15 * * Thu /usr/local/bin/mycronjob.sh  # execute every Thursday at 3 p.m.
*/10 * * * * /scripts/monitor.sh           # execute on every 10 minutes
*/5 08-18/2 * * * /usr/local/bin/mycronjob.sh # execute on every 5 minutes during every hour between 8 a.m. and 5:58 p.m.
01 09-17 * * * /usr/local/bin/hourlyreminder.sh # execute at regular times(every houer) during normal business hours
* * * jan,may,aug *  /script/script.sh      # execute on selected months
0 17 * * sun,fri  /script/script.sh  # execute on selected days
0 2 * * sun  [ $(date +%d) -le 07 ] && /script/script.sh # execute on first sunday of every month
0 */4 * * * /scripts/script.sh  # execute on every four hours
```
Schedule a cron to execute on every 30 Seconds.

To schedule a task to execute every 30 seconds is not possible by time parameters, But it can be done by schedule same cron twice as below.
```
* * * * * /scripts/script.sh
* * * * *  sleep 30; /scripts/script.sh
```
To configure multiple tasks with single cron, Can be done by separating tasks by the semicolon ( ; ).
```
* * * * * /scripts/script.sh; /scripts/scrit2.sh
```
Schedule tasks to execute on yearly ( @yearly  timestamp is similar to “0 0 1 1 *”. It will execute a task on the first minute of every year
```
@yearly /scripts/script.sh
```
Schedule tasks to execute on monthly @monthly timestamp is similar to “0 0 1 * *”. It will execute a task in the first minute of the month.
```
@monthly /scripts/script.sh
```
Schedule tasks to execute on Weekly ( @weekly ).

@weekly timestamp is similar to “0 0 1 * mon”. It will execute a task in the first minute of the week

@weekly /bin/script.sh

Schedule tasks to execute on daily @daily timestamp is similar to “0 0 * * *”. It will execute a task in the first minute of every day
```
@daily /scripts/script.sh
```
Schedule tasks to execute on hourly @hourly timestamp is similar to “0 * * * *”. It will execute a task in the first minute of every hour
```
@hourly /scripts/script.sh
```
Schedule tasks to execute on system reboot ( @reboot ).

@reboot is useful for those tasks which you want to run on your system startup. It will be the same as system startup scripts. It is useful for starting tasks in the background automatically.
```
@reboot /scripts/script.sh
```
Redirect Cron Results to specified email account.

By default, cron sends details to the current user where cron is scheduled. If you want to redirect it to your other account, can be done by setup MAIL variable like below
```
# crontab -l
MAIL=blaataap
0 2 * * * /script/backup.sh
```
Taking backup of all crons to plain text file.
Check current scheduled cron:
```
# crontab -l
MAIL=blaataap
0 2 * * * /script/backup.sh
```
Backup cron to text file:
```
# crontab -l > cron-backup.txt
# cat cron-backup.txt
MAIL=blaataap
0 2 * * * /script/backup.sh
```
Removing current scheduled cron:
```
# crontab -r
# crontab -l
```
no crontab for root

Restore crons from text file:
```
# crontab cron-backup.txt
# crontab -l
MAIL=blaataap
0 2 * * * /script/backup.sh
```



#### Troubleshoot
```
# check cron logs
var/log/cron
/var/log/syslog
# Redirect cron output to a file
* * * * * sh /path/to/script.sh &> log_file.log
```