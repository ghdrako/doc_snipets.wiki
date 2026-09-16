---
tags:
  - cloud
  - cloudsql
  - database
  - gcp
---

# GCP alloydb

* https://docs.cloud.google.com/alloydb/docs
* [AlloyDB for PostgreSQL Intelligent Scalable Storage](https://cloud.google.com/blog/products/databases/alloydb-for-postgresql-intelligent-scalable-storage)
* [AlloyDB for PostgreSQL under the hood: Columnar engine](https://cloud.google.com/blog/products/databases/alloydb-for-postgresql-columnar-engine)
* [Deep Dive into Google’s AlloyDB Architecture for PostgreSQL](https://www.dragonsegg.xyz/google-alloydb-architecture-deep-dive/)
* [AlloyDB for PostgreSQL under the hood: Business continuity](https://dataintegration.info/alloydb-for-postgresql-under-the-hood-business-continuity)



* [Verify Columnar Engine Usage with AlloyDB Operational Views](https://medium.com/google-cloud/verify-columnar-engine-usage-with-alloydb-operational-views-846258121045) by [Anish Nair](https://medium.com/@nairanish)
* [Leverage Google Cloud Logging + Monitoring for Custom Cloud SQL for Postgres or AlloyDB Alerts](https://stborden.wordpress.com/2023/02/03/leverage-google-cloud-logging-monitoring-for-custom-cloud-sql-for-postgres-or-alloydb-alerts/) by [Shane Borden](https://stborden.wordpress.com/about/)
* [Essential SQL for exploring AlloyDB Columnar Engine](https://medium.com/google-cloud/alloydb-columnar-engine-views-2d8099a11317) by [Deepak Mahto](https://medium.com/@mahtodeepak)
* [Enhancing Google Cloud AlloyDB Interaction with Custom psql Shortcuts](https://medium.com/google-cloud/enhancing-google-cloud-alloydb-and-postgresql-interaction-with-custom-psql-shortcuts-f0fdc3ce55c3) by [Deepak Mahto](https://medium.com/@mahtodeepak)
* [An Initial Test of Google’s AlloyDB Columnar Engine](https://blog.pythian.com/an-initial-test-of-googles-alloydb-columnar-engine/) by [Simon Pane](https://blog.pythian.com/author/pane/)

* https://www.youtube.com/watch?v=o5pKfH0Tonw

AlloyDB is actually a cluster of virtual machines with shared storage. This allows you 
to have one machine acting as the principal for data collection, but other VMs can be used 
as readable secondaries, offloading some of the work. This also adds redundancy and 
resiliency to your PostgreSQL instance.  

Operations within the AlloyDB are mostly the same as within any other PostgreSQL 
instance. Monitoring is a little different since you’re monitoring both an instance of 
PostgreSQL, but also a cluster of virtual machines.



Citus and Timescale are postgres extensions that focus on partitioning data primarily. Citus focused on scaling out across multiple nodes based on whatever primary key you wanted. Timescale focused on single-node and then added multiple nodes later, focused on time (or other integer-based values) and more utilities around time-based analysis.
The Citus team also had a columnar data storage extension that's finally more production ready and Timescale created their own implementation by using columnar data but still storing it in the default rowstore and handling the differences in the query layer.

Aurora Postgres and AlloyDB are fundamentally the same thing and involve taking the "top" portion of actual PostgreSQL (wire protocol, parser, query planner, etc) and attaching it to their own rebuilt storage layer. Since storage is the bottleneck, they can scale that out using their cloud architecture and make it seamless to the DB compute layer on top. Other open-source databases like Yugabyte also follow this approach with their own data layer implementation to add distribution and replication.

* https://cloud.google.com/alloydb/pricing
* https://cloud.google.com/alloydb/docs/columnar-engine/about
* https://cloud.google.com/alloydb/docs/omni/omni-cli
* https://cloud.google.com/alloydb/docs/cluster-create#gcloud

#### AlloyDB Omni
* [install AlloyDB Omni ](https://cloud.google.com/alloydb/docs/omni/install)
* [Install AlloyDB Omni on a VM](https://cloud.google.com/alloydb/docs/omni/quickstart)
* https://weidongzhou.wordpress.com/2023/08/18/gcp-alloydb-blog-series-part-2-install-alloydb-omni/

AlloyDB Omni - Downloadable edition of AlloyDB, designed to run anywhere—in your data center, on your laptop, at the edge, and in any cloud.
* https://cloud.google.com/alloydb/omni?hl=pl
* https://cloud.google.com/alloydb/docs/omni/quickstart