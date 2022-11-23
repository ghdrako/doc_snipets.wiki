### PostgreSQL Log Levels
To can change the log level of PostgreSQL using the ``log_min_error_statement`` parameter in the PostgreSQL configuration file, selecting any of the following levels:
* **DEBUG1, DEBUG2, DEBUG3… DEBUG5**: Gives developers more detailed information
* **INFO**: Retrieves specific data requested by a user like verbose output
* **NOTICE**: Offers useful information to users like identifier truncation
* **WARNING**: Delivers warnings of likely problems
* **ERROR**: Registers errors, including those that cause any command to abort
* **LOG**: Logs data like checkpoint activity, which can be useful for the administrator
* **FATAL**: Occurs for errors that caused the current running session to abort
* **PANIC**: Occurs for errors that cause all database sessions to abort

### Log Types
Log can divide them into two types: admin-specific logs and application-user-specific logs.

Admin-specific logs help manage the PostgreSQL server. If the server is not working properly, these can provide the reason for this and aid in troubleshooting.

There are two types of admin-specific logs:
* **Startup logs**: These show all the important events and any issues (for example, due to any misconfigurations) during the startup process of your PostgreSQL server.
* **Server logs**: These can help you identify anything going wrong with the PostgreSQL server at runtime from an admin perspective. They are located in the default location of your installation or as prescribed by you in the PostgreSQL configuration file.


