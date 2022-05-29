Cloud Storage
Storage Classes
Storage Class  | gsutil Name | min duration | avaliability   | description
-------------  | ----------- | ------------ | -------------  | ------------
Standard       | STANDARD    | None         | >99.99%/99.99% |
Nearline       | NEARLINE    | 30 days      | 99.95%/99.9%   | - once a month min 30 dey - buckup
Coldline       | COLDLINE    | 90 days      | 99.95%/99.9%   | - once a year  min 90 day - archiving and disaster revovery
Archive        | ARCHIVE     | 365 days     | 99.95%/99.9%   |


Object Livecycle Managament

Availability
* multi-region
* dual-region
* regional

Access Control
* Cloud IAM
* ACL - how can access objects in buckets (max 100 ACL per object) Permition(Owner Writer Reader) Scope(user,group ex AllUsers,ALlAuthenticatedUsers) ACL entry = [scope + permition]
* signed URL (and timed) gsutil signurl -d 10m path/to/privatekey.p12 gs://bucket/object operation permmitet in ticket (HTTP GET,PUT DELETE)
* signed Policy Document


* Object change Notification - web Hook
* Pub Sub Object change Notification - better (faster and cost effective)

Strong Global Cosistency
* Read-after-write
* Read-after-metadata-update
* Read-after-update
* Read-after-delete
* Bucket listing
* Object listing
* Granting access to resource
