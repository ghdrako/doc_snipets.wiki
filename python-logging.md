```
import logging
# Generate two logs with different severity levels
logging.warning('This is a warning message')
logging.info('This is an info message')
```
The logs are, by default, routed to stdout

Three basic elements used for logging in Python:
* A formatter, which describes how the full log is going to be presented, attaching metadata like the timestamp or the severity.
* A handler, which decides how the logs are propagated. It sets the format of the logs through the formatter, as defined above.
* A logger, which produces the logs. It has one or more handlers that describe how the logs are propagated.

```
import sys
import logging
# Define the format
FORMAT = '%(asctime)s.%(msecs)dZ:APP:%(name)s:%(levelname)s:%(message)s'
formatter = logging.Formatter(FORMAT, datefmt="%Y-%m-%dT%H:%M:%S")
# Create a handler that sends the logs to stdout
handler = logging.StreamHandler(stream=sys.stdout)
handler.setFormatter(formatter)
# Create a logger with name 'mylogger', adding the handler and setting
# the level to INFO
logger = logging.getLogger('mylogger')
logger.addHandler(handler)
logger.setLevel(logging.INFO)
# Generate three logs
logger.warning('This is a warning message')
logger.info('This is an info message')
logger.debug('This is a debug message, not to be displayed')
```



### Detecting expected errors


### Handlers https://docs.python.org/3/howto/logging.html#useful-handlers.
* ``StreamHandler`` - the destination of the stream to be sys.stdout
* ``FileHandler`` to send the logs to a file
* ``SysLogHandler`` to send logs to a syslog destination
* ``TimeRotatingFileHandler``, which rotates the logs based on time, meaning it stores the last defined time, and archives older versions.
