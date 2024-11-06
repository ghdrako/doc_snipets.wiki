A table format helps to organize the data files for each table. It consists of information related to data files like schema details, file cre
ate and update time, number of records in each file, and record-level operation types (addition and deletion). Table formats give data lakes ACID features, support for updates and deletes, and data-skipping capabilities, thus improving the performance of queries.

Three popular open table formats—Apache Iceberg, Apache Hudi, and Delta Lake for implementing lakehouse architecture.

#### Iceberg
Supported by various vendor platforms, including Dremio, Snowflake, and Tabular. It has rich feature set and ability to support Parquet, ORC, and Avro file formats. 

Iceberg consists of two major parts: a metadata layer and a data layer.

![obraz](https://github.com/user-attachments/assets/c387df05-61f7-45bc-acf1-9647616c3220)

The directory structure of Iceberg is as follows:
* Iceberg catalog -  gives the table location and points to the latest metadata file.
* Metadata layer - consists of multiple elements:
  * Like the Hive metastore, Iceberg stores the schema details partition information in a metadata file.
  * There is a section in the metadata file known as Snapshot. Each snapshot points to a file known as a “manifest list.” For every new transaction, a new snapshot is added to the metadata file.
  * A manifest list points to all the manifest files that belong to specific snapshots.
  * These manifest files store a list of data files and column statistics details.
* Data layer
  * Iceberg supports Parquet, ORC, and Avro file formats for writing the data in files