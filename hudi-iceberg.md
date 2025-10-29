Apache Hudi (Hadoop Upserts Deletes and Incrementals) is an open-source data lake framework that helps you manage large-scale data efficiently on top of distributed storage systems like HDFS, Amazon S3, Azure Blob Storage, or Google Cloud Storage.

It enables incremental data processing and provides features traditionally found in databases — such as upserts, deletes, and transactions — directly on your data lake.

Apache Hudi i Apache Iceberg mają ten sam cel:
* Uczynić z data lake coś w rodzaju bazy danych — czyli dodać transakcyjność, wersjonowanie, upserty, time travel i spójność.
* Bez nich, surowy S3/HDFS to tylko zbiór plików — a nie system danych.


Cecha | Apache Hudi | Apache Iceberg
-- | -- | --
🎯 Cel główny | Streaming + Incremental ingestion (real-time pipelines) | Batch analytics + dużej skali zapytania SQL
🧠 Architektura | Zarządza zarówno danymi, jak i zmianami (log + parquet) | Oddziela metadane od danych – czyste snapshoty
⚙️ Tryby przechowywania | Copy-on-Write (COW) i Merge-on-Read (MOR) | Snapshot-based (tylko „pełne wersje”)
🔁 Upserty / CDC | ✅ Wbudowane wsparcie dla upsert/delete (idealne dla Kafki i CDC) | ⚠️ Działa, ale nieco mniej wydajnie (trzeba przepisywać pliki)
⚡ Streaming (Flink/Spark) | Bardzo mocna integracja z Flink, Spark Structured Streaming | Wsparcie rośnie, ale dopiero się rozwija
🧾 Time travel / wersjonowanie | ✅ Pełne | ✅ Pełne
📊 Integracja z query engines | Hive, Spark, Flink, Presto, Trino, Athena | Spark, Flink, Trino, Snowflake, BigQuery, Athena, etc.
🧱 Metadane | Trzymane częściowo w .hoodie/ i w logach | Przechowywane w osobnym katalogu metadata/ z plikami manifestów
🔍 Performance przy czytaniu | Czasem wolniejsze (bo musi łączyć log + base files w MOR) | Bardzo szybkie – snapshot ma już gotową strukturę
🧰 Zastosowanie | ETL, streaming, incremental pipelines, CDC | Analytics, BI, data warehouse replacement
☁️ Adopcja | Uber, Amazon, Tencent, Alibaba, Bytedance | Netflix (twórca), Apple, Adobe, Airbnb, Snowflake

#### Apache Hudi:

👉 Myślisz w kategoriach ciągłego dopisywania i aktualizowania danych
(np. dane z Kafki, upserty z bazy OLTP, eventy IoT)

Pipeline: Kafka → Spark/Flink → Hudi (S3) → Presto/Athena/Hive
Kafka → Spark/Flink → Hudi (S3) → Presto/Athena/Hive

* Piszesz często, czytasz często.
* Chcesz aktualizować rekordy.
* Hudi sam dba o to, które rekordy są aktualne.

#### Apache Iceberg:

👉 Myślisz w kategoriach czystych snapshotów tabel
(np. duże wsady danych, raporty BI, batch analytics)

Pipeline:Spark/Flink → Iceberg (S3) → Trino/Snowflake/BigQuery
* Rzadziej piszesz, ale za to chcesz szybkie zapytania analityczne.
* Iceberg świetnie optymalizuje metadane i partycjonowanie.
* Ma bardzo dobrą integrację z narzędziami BI (np. Snowflake, Dremio).



Jeśli chcesz... | Wybierz
-- | --
Budować real-time pipeline (Kafka → S3) | 🟢 Hudi
Robić CDC i upserty z baz relacyjnych | 🟢 Hudi
Budować data lakehouse z dużymi wsadami danych | 🟣 Iceberg
Skupić się na BI i analizie (np. z Trino/Snowflake) | 🟣 Iceberg
Mieć minimalny narzut i prostą integrację | 🟣 Iceberg
Mieć maksymalną elastyczność i streaming + batch w jednym | 🟢 Hudi

