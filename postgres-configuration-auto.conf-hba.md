* https://www.postgresql.org/docs/current/config-setting.html

Every configuration parameter is associated with a **context**, and depending on the context, you
can apply changes with or without a cluster restart. Available contexts are as follows:
* **internal**: A group of parameters that are set at compile time and therefore cannot be changed at runtime.
* **postmaster**: All the parameters that require the cluster to be restarted (that is, to kill the postmaster process and start it again) to activate them.
* **sighup**: All the configuration parameters that can be applied with a SIGHUP signal sent to the postmaster process, which is equivalent to issuing a reload signal in the operating system service manager.
* **backend** and superuser-backend: All the parameters that can be set at runtime but will be applied to the next normal or administrative connection.
* **user and superuser**: A group of settings that can be changed at runtime and are immediately active for normal and administrative connection.


The ``postgresql.auto.conf`` file has the very same syntax as the main ``postgresql.conf`` file but is automatically overwritten by PostgreSQL when the configuration is changed at runtime directly within the system, by means of specific administrative statements such as ``ALTER SYSTEM``.
The ``postgresql.auto.conf`` file is always loaded at the very **last moment**, therefore **overwriting other settings**. In a fresh installation, this file is empty, meaning it will not overwrite any other custom setting.

PostgreSQL configuration files are stored in the ``/etc/postgresql/<version>/main`` directory. For example, if you install PostgreSQL 12, the configuration files are stored in the ``/etc/postgresql/12/main`` directory.

The configuration file is reread whenever the main server process receives a ``SIGHUP`` signal; this signal is most easily sent by running ``pg_ctl reload`` from the command line or by calling the SQL function pg_reload_conf(). The main server process also propagates this signal to all currently running server processes, so that existing sessions also adopt the new values (this will happen after they complete any currently-executing client command). Alternatively, you can send the signal to a single server process directly.


PostgreSQL data directory contains a file ``postgresql.auto.conf`` , which has the same format as ``postgresql.conf`` but is intended to be edited automatically, not manually.This file holds settings provided through the [ALTER SYSTEM](https://www.postgresql.org/docs/current/sql-altersystem.html) command. This file is read whenever postgresql.conf is, and its settings take effect in the same way. Settings in postgresql.auto.conf override those in postgresql.conf.


The system view [pg_file_settings](https://www.postgresql.org/docs/current/view-pg-file-settings.html) can be helpful for pre-testing changes to the configuration files, or for diagnosing problems if a SIGHUP signal did not have the desired effects.


* ``ALTER SYSTEM`` command provides an SQL-accessible means of changing global defaults; it is functionally equivalent to editing ``postgresql.conf``
* [ALTER DATABASE](https://www.postgresql.org/docs/current/sql-alterdatabase.html) command allows global settings to be overridden on a per-database basis
* [ALTER ROLE](https://www.postgresql.org/docs/current/sql-alterrole.html) command allows both global and per-database settings to be overridden with user-specific values.

System view [pg_settings](https://www.postgresql.org/docs/current/view-pg-settings.html) can be used to view and change session-local values.
* select * from pg_settings
*  SHOW ALL
* SET configuration_parameter TO DEFAULT;
* UPDATE pg_settings SET setting = reset_val WHERE name = 'configuration_parameter';

#### PostgreSQL HBA

The PostgreSQL HBA file (pg_hba.conf) is another text file that contains the connection allowance:
it lists the databases, users, and networks that are allowed to connect to your cluster. The HBA
method can be thought of as a firewall embedded into PostgreSQL.
```
<connection-type> <database> <role> <remote-machine> <auth-method>
```
* connection-type is the type of connection supported by PostgreSQL and is either local (meaning via operating system sockets), host (TCP/IP connection, either encrypted or not), or hostssl (TCP/IP encrypted only connection), or nohostssl (TCP/IP non-encrypted connections).
* database is the name of a specific database that the line refers to or the special keyword all, which means every available database. The special replication keyword is used to handle a special type of connection used to replicate the data to another cluster, and it will be explained in later chapters.
* role is the specific role (either a username or a group) that the line refers to or the special keyword all, which means all available roles (and groups).
* connection-type is the type of connection supported by PostgreSQL and is either ``local`` (meaning via operating system sockets), ``host`` (TCP/IP connection, either encrypted or not), or ``hostssl`` (TCP/IP encrypted only connection), or ``nohostssl`` (TCP/IP non-encrypted connections).
* database is the name of a specific database that the line refers to or the special keyword all, which means every available database. The special replication keyword is used to handle a special type of connection used to replicate the data to another cluster, and it will be explained in later chapters.
* role is the specific role (either a username or a group) that the line refers to or the special keyword all, which means all available roles (and groups).

The authentication method ``trust`` should never be used; it allows any role to connect to the database if the Host-Based-Access (HBA) has a rule that matches the incoming connection. This is the method that is used when the cluster is initialized in order to enable the freshly created superuser to connect to the cluster. You can always use this trick as a last resort if you get yourself locked out of your own cluster.

Example
```
host all luca carmensita scram-sha-256
hostssl all test 192.168.222.1/32 scram-sha-256
host digikamdb pgwatch2 192.168.222.4/32 trust
host digikamdb enrico carmensita reject
```
The first line indicates that the user luca can connect to every database within the cluster (via the
all clause) via a TCP/IP connection (via the host clause) coming from a host named carmensita,
but he must provide a valid username/password to verify the SCRAM authentication method.

The second line states that the user test can connect to every database in the system over an
SSL-encrypted connection (see the hostssl clause), but only from a machine that has the IPv4
address of 192.168.222.1; again, the credentials must pass the SCRAM authentication method.

The third line states that access to the digikamdb database is granted only to the pgwatch2 user
over a nonencrypted connection from the host 192.168.222.4; this time, access is granted (trust)
without any credential being required.

Finally, the last line rejects any incoming connection from the host named carmensita, opened
by the user enrico against digikamdb; in other words, enrico is not able to connect to digikamdb
from the carmensita host.