Cloud Storage
Storage Classes
* Regional - used in one region
* Multi-Regional - used globally - geo redundancy - in store 2 geographic location - placed only on lulti regiona location US,Asia,Europe
* Nearline - once a month min 30 dey - buckup
* Coldline - once a year  min 90 day - archiving and disaster revovery

Object Livecycle Managament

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
