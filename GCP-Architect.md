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
    Database Migration Services to 

Technical requirements
    Google Kubernetes Engine (GKE) cluster to run container based web applications on cloud and on-prem in consistent manner. The clusters provide dynamic scalability feature to grow in size in case of higher traffic.
    Cloud Interconnect to provide high-performance and secure connectivity between on-premise and Google cloud based systems.
    Cloud Monitoring for consistent Cloud Logging, Monitoring, Alerting mechanism in hybrid environment.
    Anthos config management to create and apply common configuration across both on-premises and in cloud in a consistent way.
    Cloud Pub/Sub to ingest data from new providers in real-time data processing flow.
Executive statement


GKE offers a simple way to use their existing containerized applications


Role wazno znac BigQuery !!!
Cloud Storage i VM-ki tez role

Rozroniac role viewer - ktore pozwalaja wejrzec do srodka a browser - kproject browser audytor widzi projekty ale nie wejdzie zobaczyc co w srodku

Role skladaja sie z previgiles ale privileges nie da sie przydzielic Role przydzilela sie do grupie. Po to mamy chierarchie resorsow aby przydzielac role. Czesto foldery a nie projekty gdzie przydzielamy role. Jesli mamy team ktory zajmuje sie osobna dzialka czesto dla nich tworzymy foldery. A wewnatrz projekty zyja sa dodawane i usuwane i lepiej dawac role na poziomie folderow i projekty dodane dziedzicza role

GCP Denied IAM - od nie dawna sa Dienied polices - now feature

polices tricky - w GCP polices czy IME polkicys to myslimy o rolach 
-------
Jest jeszcze gcp org polices - ograniczenia dodatkowe - np na poziomie calej organizacji aby vm z publicznym ip albo  tworzymy zasobow tylko w regionie  Organisation Policy Constraints

IEM polices sie propaguja w dol i nie da sie zatrzymac
Organization polices jest inaczej - moze sie propagowac w dol ale jakis folder moze byc wyjatkowy np sa vm z public ip


Wszyskie GCP storage services are encrypted at rest

Kazda uslga ma swoje SLA jesli propagujecie usluge rozpraszacie na zony to podnosi SLA

Latency mesure  request in time = Tracer

3 sposby 
gsutil lub api
Storyge Transfer service na agentach - softwerowo - kontola ograniczac banderwif,pausowac mozna i wznawiac - optymalne kosztowo cost effective i regular - slowa klucze
Transper Apliance - nie jest optymalny kosztowo 100T i 400T offlinowo - drogie nie dostepne wszedzie trzeba czekac dlugo kwestia tygodni
                    60T+ ale nie low cost  


strongly consisten transaction - Cloud SQL

Memory stor - Redis klucz wartosc in memory do keszowania

time series data  IoT millin devices - BigTables


Relational database - odpada BigQuery

globaly avaliable - spaneer


Cloud Storage Dual region - nie dowolne 2 regiony tylko z par dostenych - przy DR
Nie Muli Region nie mamy kontroli gdzie sa skladowane - tylko per kontynent

Rozrzucanie po regionach ze nie tylko DR ale inteligentne ze serwuje klientom dane z najblizszego im miejsca 






Najtanszy storage a potem bigquery (jesli sie nie zmieniaja i po 90 dniach do tanszego tieru)


to deploy and scale their customer-facing web apps. Using GKE means that the
infrastructure underneath GKE is not only hosted but managed as well, providing
the cost savings from the hosting they require.

GCS Retention policy - co innego niz Life Cycle policy

Retention policy - regulacje ze logi musza byc przechowywane przez 5 lat i nikt ich nie ruszy zmodyfikuje
jesli lock i nie mozna usunac to nie mozna usunac projektu



EHR Healcare 
Case Studies - wymyslone scenariusze korporacji - opis wyzwan i celi

12 pytan odnosi sie do 2 z 4   refering to EHR Healceare case Study

jak hierarchie zasobow bys zaproponowal
jak uprawnienia przez grupy
typ lacznosci miedzy GCP a on-prem zaproponujesz


multinational - globalne
ochrona zdrowia complience sequrity ,dane wrazliwe

organisation polices
szyfrowanie danych - wlasnych kluczy CMEX CMEK KMS


