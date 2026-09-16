---
tags:
  - database
  - postgres
---

# Postgres pgstream pg stream

* https://github.com/xataio/pgstream
* https://xata.io/blog/pgstream-postgres-replication-schema-changes
* https://xata.io/blog/behind-the-scenes-speeding-up-pgstream-snapshots-for-postgresql

umożliwia strumieniowe przetwarzanie danych (stream processing),
* integruje PostgreSQL z systemami typu Kafka, Apache Flink, Debezium,
* może wspierać CDC (Change Data Capture) – czyli wyłapywanie zmian w czasie rzeczywistym.
* replikuje zmiany schematu DDL