* https://www.postgresql.org/docs/current/logical-replication.html
* https://www.depesz.com/2017/02/07/waiting-for-postgresql-10-logical-replication/
* https://www.depesz.com/2017/04/03/waiting-for-postgresql-10-logical-replication-support-for-initial-data-copy/
* https://www.depesz.com/2020/04/17/waiting-for-postgresql-13-add-logical-replication-support-to-replicate-into-partitioned-tables/

two possibilities method logical replication:
* We can capture commands before they get to the parser and transfer these commands to a second machine. [Slony](https://
www.slony.info/) - based on triggers
* We can try, in some way, to get the queries that are already parsed. Method used in logical replication

The first method was the only one available for PostgreSQL versions prior to 9.4; starting from 9.4,
there is an extension called pglogical, and since version 10.0, the logical replica has become native.

Logical replication is based on the concept that WAL segments, after being processed through a
logical decoding process that reverses the physical information in a logical information, are made
available through a publication mechanism. The primary will then start a publication process,
and the replica will start a subscription process that, by connecting to the primary’s publication,
is able to pass the decoded instructions directly to the query executor of the replica machine.



#### The replica role
