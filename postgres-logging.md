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

When it comes to application-user-specific logs, there are several important PostgreSQL logs to keep an eye on:
* **Query logs** show you all the queries that have occurred in the server; you can see the logged queries if you have ``log_statement`` enabled.
* **Transaction logs** are the record of all events performed on the database; they follow the WAL (write ahead log) standard, which is not meant to be human readable. WAL is a way to keep a record of all actions performed on the database and can be used to recover from a catastrophic failure. The ``pg_receivexlog plugin`` can show the transaction logs streamed by your PostgreSQL server.
* **Connection logs** are useful to find any unwanted connections to the server. You can enable ``log_connections`` in the ``postgresql.conf`` file to log each attempt to connect to your server; ``log_disconnections`` lets you see all the clients that disconnected from the server.
* **Error logs** help you identify if any of your queries create unwanted issues in the server; ``log_min_error``_statement controls the error statement logging severity level.
* **Audit logs** and access logs are critical from the admin’s point of view. The former show changes made to the database, while the latter identify who made what queries; these can be enabled via the ``log_statement`` configuration or a PostgreSQL plugin like ``pgAudit``.
