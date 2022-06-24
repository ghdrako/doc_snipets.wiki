
In Google Cloud, data at rest is encrypted by default in all platform products. A data
is "at rest" when it's not being transferred over the network but simply stored on a GCP
service for eventual retrieval. This includes VM disks, disk snapshots, and data stored in
Cloud Storage or any other GCP service. Data at rest is encrypted at the storage level using
AES256.

There are three options available for server-side encryption:
* **Google-Managed Encryption Keys**: This is where Cloud Storage will manage encryption keys on behalf of the customer, with no need for further setup.
* **Customer-Supplied Encryption Keys (CSEKs)**: This is where the customer creates and manages their encryption keys.
* **Customer-Managed Encryption Keys (CMEKs)**: This is where the customer generates and manages their encryption keys using GCP's Key Management
Service (KMS).

There is also the **client-side encryption option**, where encryption occurs before data is sent to Cloud Storage and additional encryption takes place at the server side.

The **data encryption keys (DEKs)** are stored near the data and are themselves encrypted
with keys, a processed referred to as key wrapping. You can manage the wrapping **key
encryption keys (KEKs)** using Cloud **Key Management Service (KMS)** on GCP. KEKs
are further encrypted (wrapped) by an internal master key exclusively stored and used
within Google's central KMS, which is redundant and globally distributed. The Master
Key is distributed in memory for faster retrieval and backed up on hardware devices. Each
Cloud KMS server fetches a copy of the **Master Key** during startup as a hard dependency,
and a new copy is retrieved every day. The **Master Key** is refreshed by Google on
a monthly basis. 

* [Cloud External Key Manager EKM](https://cloud.google.com/kms/docs/ekm)
* [Customer-managed encryption keys CMEK](https://cloud.google.com/kms/docs/cmek)


Google Cloud offers the following services for key management:
* Google Managed Keys
* Customer Managed Keys with Cloud Key Management Service
* Customer Managed keys with a third-party key management system