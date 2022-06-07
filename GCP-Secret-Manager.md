Resoure:
* https://cloud.google.com/community/tutorials/secrets-manager-python
* https://cloud.google.com/secret-manager/docs/create-secret?hl=en
* https://www.youtube.com/watch?v=doLlQnV0I-4

Secret Manager is a convenient and secure system that's used to store certificates,
passwords, or API keys. Storing this sensitive data in a central location allows for a
single source of truth to manage, access, and audit secrets across Google Cloud. Secret
Manager also allows access policies to be set for each secret. Additionally, audit logs can
be configured for each secret access. This service is an alternative for third-party secret
management systems such as Hashicorp Vault.

Feature:
* Global Names and replication - its global but optionally data can be stored regional
* Varsioning - no limit of number of version
* Pronciples of least privilage - secret created at project level
* Audit logging
* Strong encryption

