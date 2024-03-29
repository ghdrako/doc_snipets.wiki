
```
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