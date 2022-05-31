    ### Compute Engine
    * disks
    * snapshot
    * maschine metadata

    ### Instance Template/Instance Groups
    
    ### App Engine – Standard/Flexible
    ### GKE - Kubernetes
    ### Organizacja zasobów w GCP
    ### Cloud IAM
    ###Usługi przechowywania danych:
    Cloud Storage, Cloud Bigtable, Cloud SQL, Cloud Spanner, Cloud Datastore, Cloud Memory
    * Skalowanie
    * Zastosowanie
    * jaka retencja danych
    * w jakim stopniu sa uslugami zarzadzalnymi    
    ### VPC !!!
    ### Load balancing – global/regional
    ### Google Kubernetes Engine
    ### BigData (Dataprep, Dataflow, BigQuery, Pub/Sub)
    ### ML Cloud Data Studio Cloud Iot Core CloudNAT CloudDNS
    ### Stackdriver!

    Pytania biznesowe - aspekty wazne dla klienta:
    * niezawodnosc
    * skalowanie
    * automatyzacja

## Scenarios
#### EHL Healtcare
https://reviewnprep.com/blog/how-to-work-on-gcp-case-study-ehr-healthcare/
https://reviewnprep.com/blog/six-steps-to-google-professional-cloud-architect-certification/

1. Identyfication service
Solution concept
   * Google Kubernetes Engine (GKE) cluster with auto-scaling feature enabled for scaling of the environment.
   * CI/CD pipeline using Cloud Repository, Jenkin builds, Docker, Container registry, Terraform tools. This helps development team to focus on building new functions while the automated continuous deployments reduce the ‘Time to Market’ cycles for releasing new features.
  * **Google Cloud Directory Sync** allows to synchronize the user data into Google IAM from Microsoft Active Directory which is being used on-premise by EHR.
Existing technical environment
  * **Apigee platform** for developing and managing APIs by providing proxy layer as abstraction for existing backend services APIs.
  * **Cloud SQL with MySQL, SQL Server**. Memorystore is in-memory service for Redis and Memcached. **Cloud Datastore** is the closest native option for migrating MongoDB tables. However, **MongoDB Atlas on Google Cloud** is fully managed service from MongoDB that makes the data migration easier.
Business requirements
    Multi-cluster design provides maximum availability for customer facing applications.
    Cloud Monitoring to provide centralised visibility on system performance, logs, alerts etc.
    BigQuery provides scalable data analytics for deriving useful business insights using built-in features like machine learning.
    Content Delivery Network (CDN) – uses Google edge network to deliver content closer and faster to users with reduced latency.
    BigQuery ML modules generate predictions based on industry trends by analysing large data in BigQuery data warehouse.
    Google Cloud operations. Cloud Logging and Cloud Monitoring allow us to search, analyze, monitor, and alert on data and events. 
    They also require log retention. For cost-saving, we could utilize Cloud Storage. 
    Google Cloud Hybrid Connectivity options here, specifically around dedicated interconnect   
    When we think of DR with databases, we should be thinking about multi-region, highly available instances. 
    Cloud SQL instances offer high availability through synchronous replication to persistent disks in different zones.

Technical requirements
    Google Kubernetes Engine (GKE) cluster to run container based web applications on cloud and on-prem in consistent manner. The clusters provide dynamic scalability feature to grow in size in case of higher traffic.
    Cloud Interconnect to provide high-performance and secure connectivity between on-premise and Google cloud based systems.
    Cloud Monitoring for consistent Cloud Logging, Monitoring, Alerting mechanism in hybrid environment.
    Anthos config management to create and apply common configuration across both on-premises and in cloud in a consistent way.
    Cloud Pub/Sub to ingest data from new providers in real-time data processing flow.
Executive statement


GKE offers a simple way to use their existing containerized applications
to deploy and scale their customer-facing web apps. Using GKE means that the
infrastructure underneath GKE is not only hosted but managed as well, providing
the cost savings from the hosting they require.