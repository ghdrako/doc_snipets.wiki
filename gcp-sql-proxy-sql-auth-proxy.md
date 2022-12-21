https://github.com/GoogleCloudPlatform/cloud-sql-proxy

When the proxy authenticates under the Compute Engine VM's default service account, the VM must have at least the ``sqlservice.admin`` API scope (i.e., "https://www.googleapis.com/auth/sqlservice.admin") and the associated project must have the SQL Admin API enabled. The default service account must also have at least writer or editor privileges to any projects of target SQL instances.

The proxy also supports three flags related to credentials:

    --token to use an OAuth2 token
    --credentials-file to use a service account key file
    --gcloud-auth to use the Gcloud user's credentials (local development only)
