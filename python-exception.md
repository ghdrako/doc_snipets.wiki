```
try:
  print(5/0)
except ZeroDivisionError:
  print("You can't divide by zero!")
```

#### loging exception message
Logging an exception in python with an error can be done in the ``logging.exception()`` method. This function logs a message with level ERROR on this logger. The arguments are interpreted as for debug(). Exception info is added to the logging message. This method should only be called from an exception handler.

```
import logging
 
try:
    printf("GeeksforGeeks")
except Exception as Argument:
    logging.exception("Error occurred while printing GeeksforGeeks")
````

```
try:
    main_loop()
except Exception:
    logger.exception("Fatal error in main loop")
```

By default, logger.exception uses the log level of ERROR. Alternatively, you can use the regular logging methods— logger.debug(), [logger.info](https://logger.info/)(), logger.warn(), etc.—and pass the exc_info parameter, setting it to True:
```
while True:
    try:
        main_loop()
    except Exception:
        logger.error("Fatal error in main loop", exc_info=True)
```
Setting ``exc_info`` to ``True`` will cause the logging to include the full stack trace…. exactly like logger.exception() does. The only difference is that you can easily change the log level to something other than error: Just replace logger.error with logger.warn, for example.