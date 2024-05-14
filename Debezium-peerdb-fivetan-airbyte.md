### PeerDB
* https://blog.peerdb.io/benchmarking-postgres-replication-peerdb-vs-airbyte

### Airbyte
* https://airbyte.com/
* https://github.com/PacktPublishing/Fundamentals-of-Analytics-Engineering/blob/main/chapter_8/guides/setting_up_airbyte_cloud.md

### Fivetan
https://www.fivetran.com/

### Debezium

* https://www.baeldung.com/debezium-intro
* https://debezium.io/documentation/reference/2.2/operations/debezium-server.html
* https://debezium.io/documentation/reference/stable/operations/debezium-server.html
* https://medium.com/google-cloud/change-data-capture-with-debezium-server-on-gke-from-cloudsql-for-postgresql-to-pub-sub-d1c0b92baa98
* https://debezium.io/documentation/reference/stable/integrations/serdes.html
* https://blog.devgenius.io/realtime-change-data-capture-to-bigquery-no-kafka-no-dataflow-fb4a6994441b
* https://cloud.google.com/dataflow/docs/guides/templates/provided/mysql-change-data-capture-to-bigquery
Full refresh:

* https://stackoverflow.com/questions/57753480/use-debezium-to-capture-the-existing-data-full-refresh?rq=3
Postgres:
* https://debezium.io/documentation/reference/1.4/connectors/postgresql.html
#### Debezium Server
* https://debezium.io/documentation/reference/operations/debezium-server.html
The Debezium server is a configurable, ready-to-use application that streams change events from a source database to a variety of messaging infrastructures.

#### Postgres
* https://debezium.io/documentation/reference/stable/postgres-plugins.html
* https://debezium.io/documentation/reference/stable/connectors/postgresql.html
Debezium’s supported logical decoding plug-ins,
* [decoderbufs](https://github.com/debezium/postgres-decoderbufs/blob/main/README.md) or
* [pgoutput](https://github.com/postgres/postgres/blob/master/src/backend/replication/pgoutput/pgoutput.c)
#### Debezium sink options:
* https://infinitelambda.com/postgres-cdc-debezium-google-pubsub/
​​Debezium provides a ready-to-use application that streams change events from a source database to messaging infrastructure like 
* Amazon Kinesis, 
* Google Cloud Pub/Sub, 
* Apache Pulsar or 
* Redis (Stream)