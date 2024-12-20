* https://github.com/debezium/debezium-server
* https://gist.github.com/jpsoroulas/30e9537138ca62a79fe261cff7ceb716
* https://medium.com/nerd-for-tech/debezium-server-to-cloud-pubsub-a-kafka-less-way-to-stream-changes-from-databases-1d6edc97da40

* https://github.com/debezium/debezium-server
* https://gist.github.com/jpsoroulas/30e9537138ca62a79fe261cff7ceb716
* https://medium.com/nerd-for-tech/debezium-server-to-cloud-pubsub-a-kafka-less-way-to-stream-changes-from-databases-1d6edc97da40

#### Install
1. Download 
```
wget https://repo1.maven.org/maven2/io/debezium/debezium-server-dist/3.0.4.Final/debezium-server-dist-3.0.4.Final.tar.gz
tar -xzf debezium-server-dist-3.0.4.Final.tar.gz
cd debezium-server
```
2. Configure
W katalogu debezium-server/config wymagany jest pliku konfiguracyjnego `application.properties` lub `application.yaml` 

#### Konfiguracja polaczenia do postgres z ssl-em:
Wyjaśnienie kluczy SSL:

* `debezium.database.sslmode` -  Ustawia tryb SSL. Możliwe wartości to:
  * `disable`: Brak SSL.
  * `require`: Wymaga SSL, ale nie weryfikuje certyfikatu.
  * `verify-ca`: Weryfikuje certyfikat CA.
  * `verify-full`: Weryfikuje certyfikat CA i nazwę hosta.
* `debezium.database.sslrootcert` - Ścieżka do certyfikatu CA, używanego do weryfikacji serwera PostgreSQL.
* `debezium.database.sslcert` - Ścieżka do certyfikatu klienta (PEM), używanego do uwierzytelnienia klienta.
* `debezium.database.sslkey` - Ścieżka do klucza prywatnego klienta (PEM).

```
chmod 600 client-key.pem
chmod 644 client-cert.pem server-ca.pem
```

3. Załozenie topikow
4. Run 
```
nohup ./run.sh > debezium.log 2>&1 &
```


#### PUBSUB sik Configuration
* https://debezium.io/documentation/reference/stable/operations/debezium-server.html#_google_cloud_pubsub
* https://debezium.io/documentation/reference/stable/connectors/postgresql.html

#### Snapshot
`snapshot.mode`:
* initial (default) - never performs snapshots
* always,
* no_data,
* when_needed - After the connector starts, it performs a snapshot only if it detects one of the following circumstances:
  * It cannot detect any topic offsets.
  * A previously recorded offset specifies a log position that is not available on the server.


* configuration_based,
* custom
