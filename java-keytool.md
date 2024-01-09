```
keytool -keystore mycacerts -storepass changeit -importcert -file "C:\Users\cacerts.pem" -v
 keytool -importcert -noprompt -keystore '/home/gke/deploy/acp-batch-ods-init-process-acp-TyPjEx/keystore.jks' -storepass '********' -file '/home/gke/deploy/acp-batch-ods-init-process-acp-TyPjEx/ODS_DB_KEY' -alias 'ODS_DB_KEY'  -storetype 'JKS'
```