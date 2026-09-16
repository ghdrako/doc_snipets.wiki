---
tags:
  - database
  - postgres
---

# Postgres encryption at rest

* https://stackoverflow.com/questions/45848457/postgresql-database-encryption-at-rest
* https://github.com/ghdrako/doc_snipets/wiki/postgres-crypto-sha256

Encryption can be done at 3 different layers (client-application, storage-device, data-base-itself).

#### Database encryption solution 1:

System disk encryption ([cryptsetup](https://linux.die.net/man/8/cryptsetup)/[luks](https://wiki.archlinux.org/index.php/Dm-crypt/Device_encryption))... no modification are needed on the Postgres setup in this case. This also makes clog and textual log encrypted (at rest). If you are using a google cloud VM [this guide](https://unix.stackexchange.com/questions/580793/how-to-force-a-custom-disk-encryption-on-a-google-cloud-compute-instance-gcloud/) may be useful.

#### Database encryption solution 2:
* https://github.com/percona/pg_tde
* https://www.percona.com/blog/adding-transparent-data-encryption-to-postgresql-with-pg_tde-please-test/

[PostgreSQL TDE](https://wiki.postgresql.org/wiki/Transparent_Data_Encryption) (transparent data encryption) this postgres feature implement transparent data encryption at rest for the whole database. an example is demonstrated [here](https://www.cybertec-postgresql.com/en/install-postgresql-9-6-with-transparent-data-encryption/).

![obraz](https://github.com/user-attachments/assets/7e477578-7e88-49bc-a67a-6c72d400dd24)



#### Database encryption solution 3:

[Pgcrypto](https://www.postgresql.org/docs/current/static/pgcrypto.html) can be used to encrypt part of the database instead of a solution that would encrypt everything. an example is demonstrated [here](https://marcopeg.com/2019/per-user-encryption-in-postgres).
* https://www.postgresql.org/docs/current/static/encryption-options.html
* http://www.postgresonline.com/article_pfriendly/165.html

pgsodium 