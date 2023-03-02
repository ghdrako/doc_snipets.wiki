* https://www.postgresql.org/docs/current/config-setting.html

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



