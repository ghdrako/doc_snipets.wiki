### Disk usage monitoring
```
#!/bin/bash

# Define the threshold percentage
THRESHOLD=90

# Get the current disk usage percentage for the root filesystem
CURRENT_USAGE=$(df / | grep / | awk '{print $5}' | sed 's/%//g')

# Check if current usage exceeds the threshold
if [ "$CURRENT_USAGE" -gt "$THRESHOLD" ]; then
    echo "Warning: Disk usage has exceeded $THRESHOLD%. Current usage is $CURRENT_USAGE%."
    # Send an alert (this can be customized to send an email or other notification)
fi
```