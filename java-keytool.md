* https://docs.oracle.com/javase/8/docs/technotes/tools/unix/keytool.html#keytool_option_importcert
* https://github.com/ghdrako/doc_snipets/wiki/pkcs12-keystore-maintenence-keytool-openssl
```
keytool -keystore mycacerts -storepass changeit -importcert -file "C:\Users\cacerts.pem" -v
keytool -importcert -noprompt -keystore '/home/gke/deploy/acp-batch-ods-init-process-acp-TyPjEx/keystore.jks' -storepass '********' -file '/home/gke/deploy/acp-batch-ods-init-process-acp-TyPjEx/ODS_DB_KEY' -alias 'ODS_DB_KEY'  -storetype 'JKS'
keytool -keystore "E:\Program Files\Java\jdk1.6.0_11\jre\lib\security\cacerts" -list -storepass changeit
```

```
cd C:\Program Files\Java\jdk1.7.0_09\bin
keytool -exportcert -alias androiddebugkey -keystore "C:\Users\userName\.android\debug.keystore" -list -v
```
list the content of your keystore file (and alias name)
```
keytool -v -list -keystore /path/to/keystore
keytool -list -cacerts
keytool -list -keystore "$JAVA_HOME/jre/lib/security/cacerts"
keytool -v -list -keystore cacerts
keytool -v -list -keystore <FileName>.jks
```
show only specific alias
```
keytool -list -keystore /path/to/keystore -alias foo
keytool -list -v -keystore cacerts.jks | grep 'Alias name:' | grep -i foo
```

[KeyStore Explorer](http://keystore-explorer.sourceforge.net/) open source visual tool to manage keystores.
