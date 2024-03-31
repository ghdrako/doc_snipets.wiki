#### Log function
```
log_file="/var/log/my_backup.log"
log() {
  local message="$1"
  local log_file="script.log"
  echo "$(date '+%Y-%m-%d %H:%M:%S') - $message" >> "$log_file"
}

# Usage
log "Script started."
```

#### Verbose Logging
Provide a verbose mode that logs additional information for in-depth debugging.
verbose_log() {
  [ "$VERBOSE" = true ] && echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" >> verbose.log
}

#### Debug Mode
```
if [ "$DEBUG" = true ]; then
  set -x Enable debugging
fi
if [ "$DEBUG" = true ]; then
  set +x Disable debugging
fi
```
#### Logging Levels
```
log_info() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') - INFO: $1" >> script.log
}
log_warning() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') - WARNING: $1" >> script.log
}
log_error() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') - ERROR: $1" >> script.log
}
```

#### Rotating Log Files
* implementation
```
log_file="script.log"
max_logs=5
if [ -f "$log_file" ]; then
  mv "$log_file" "$log_file.1"
fi
ls -1 "$log_file". | sort -r -n | tail -n +$max_logs | xargs -I {} rm -- {}
```


* Apache's [rotatelogs](https://httpd.apache.org/docs/2.4/programs/rotatelogs.html):
```
<your_program> 2>&1 | rotatelogs <opts> <logfile> <rotation_criteria>

```

* https://github.com/ghdrako/doc_snipets/wiki/bash-logrotate


#### Integration with Syslog
* Linux Logging Basics - Syslog, rsyslog, Journald: https://linux-audit.com/linux-logging-basics/
* The logger command on Linux https://man7.org/linux/man-pages/man1/logger.1.html
This command-line tool standardizes sending messages to your system’s logging facility (syslogd on most Linux systems).
```
logger -t my_script "Starting data import process" # '-t' adds a tag
```
```
logger -p user.notice "Script executed successfully."
```