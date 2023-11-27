By default, this file is located in the ``PGDATA`` directory.

 HBA - Host-Based Authentication

The authentication rules contain one per line (or row),each divided into columns:
* The type of connection.
* The name of the target database.
* The database user name.
* The source IP address or the network range, if applicable.
* The authentication method.

Type of connections:
* local - client is connecting using the Unix-domain socket
* host - client connects through TCP/IP protocol; this rule would match independently if the communication uses or not the Secure Sockets Layer (SSL) for encryption.
* hostssl - This rule will match any connection through TCP/IP, and SSL is enabled for encryption.  https://www.postgresql.org/docs/14/ssl-tcp.html.
* hostnossl - this rule matches any connection attempt made through TCP/IP that does not use SSL. 
* hostgssenc -Similar to the SSL connection rules, this one matches those connection attempts with TCP/IP that use Generic Security Service Application Program Interface (GSSAPI) for the encryption.
* hostnogssenc - The opposite of the previous, it only matches when the connection is made through TCP/IP and does not use GSSAPI for encryption.