 TIMEFORMAT

```
# Time format changes
TIMEFORMAT='%E elapsed'

# Function to be profiled
optimize_function() {
  sleep 2
}

# Profile the function execution
time optimize_function
```