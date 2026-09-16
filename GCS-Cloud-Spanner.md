---
tags:
  - cloud
  - gcp
---

# GCS Cloud Spanner

We should look to use Cloud Spanner when we have
requirements for **high queries per second** or to **deliver over multiple regions**. Unlike
most databases, Cloud Spanner is **globally distributed** and provides a **strongly consistent**
database service with high performance.


### ACID transactions

### Instance configurations
* Multi-regional
* Regional

### Replication
Cloud Spanner has three types of **replicas**:
* **Read/Write**: This type of replication will maintain a full copy of our data and is eligible to become a leader. This is the only type of replication that's available to single-region instances.
* **Read-Only**: This type of replication will only support reads and cannot become a leader. It will maintain a full copy of our data, which has been replicated from our read/write replica. Read-Only is only available in multi-regional configurations.
* **Witness**: This type of replication doesn't support reads, nor does it maintain a full copy of our data. Witness replication makes it easier for us to achieve quorums for writes without the compute resources that are required by a read/write replica. Witness is only available in multi-regional configurations.

### TrueTime
TrueTime is a globally distributed clock built on GPS and atomic clocks. It returns
a time interval that is guaranteed to contain the clock's actual time. TrueTime is provided
to applications on Google Servers, which allows applications to generate monotonically
increasing timestamps. Cloud Spanner uses TrueTime to assign timestamps to
transactions whenever Cloud Spanner deems the transaction to have taken place.

Point-in-time recovery

### IAM
list of predefined roles:
* **Spanner Admin**: This person has complete rights to all Cloud Spanner resources in a project.
* **Spanner Database Admin**: This person has the right to list all Cloud Spanner instances and create/list/drop databases in the instances it was created in. They can grant and revoke access to a database in the project, and they can also read and write to all Cloud Spanner databases in the project.
* **Spanner Database Reader**: This person has the right to read from the Cloud Spanner database, execute queries on the database, and view the schema for
the database.
* **Spanner Database User**: This person has the right to read and write to a Cloud Spanner database, execute SQL queries on the database, and view and update the schema for the database.
* **Spanner Viewer**: This person has the right to view all Cloud Spanner instances and view all Cloud Spanner databases.
* **Restore Admin**: This person has the right to restore databases from backups.
* **Backup Admin**: This person has the right to create, view, update, and delete backups
