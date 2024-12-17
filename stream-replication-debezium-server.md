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
3. Załozenie topikow
4. Run 
```
nohup ./run.sh > debezium.log 2>&1 &
```

