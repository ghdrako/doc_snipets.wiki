```
gcloud sql instance delete <sql-instance-name>
gcloud sql instance delete <sql-instance-name> --impersonate-service-account <sa name> # need Service Account Token Creator Role
```
### Replication
Cloud SQL supports the following types of replicas:
   * [Read replicas](https://cloud.google.com/sql/docs/mysql/replication#read-replicas)
   * [Cross-region read replicas](https://cloud.google.com/sql/docs/mysql/replication#cross-region-read-replicas)
   * [External read replicas](https://cloud.google.com/sql/docs/mysql/replication#external-read-replicas)
   * Cloud SQL replicas, when replicating from an external server


```
gcloud sql connect  qwiklabs-demo --user=root
CREATE DATABASE bike;
USE bike;
CREATE TABLE london1 (start_station_name VARCHAR(255), num INT);

USE bike;
CREATE TABLE london2 (end_station_name VARCHAR(255), num INT);

---------------------------------
Upload CSV files to tables

In your Cloud SQL instance page, click IMPORT.
In the Cloud Storage file field, click Browse, and then click the arrow opposite your bucket name, and then click start_station_data.csv. Click Select.
Select the bike database and type in "london1" as your table.
Click Import:
--------------------------------
```