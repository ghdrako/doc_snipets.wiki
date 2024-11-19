* https://github.com/brettwooldridge/HikariCP
* https://github.com/brettwooldridge/HikariCP/wiki/MySQL-Configuration
* https://examples.javacodegeeks.com/java-development/enterprise-java/hikaricp/hikaricp-connection-pooling-example/

Parameters
* connectionTimeout Default: 30000 (30 seconds)
* maximumPoolSize Default: 10
* autoCommit Default: true
* idleTimeout  This setting only applies when minimumIdle is defined to be less than maximumPoolSize. Idle connections will not be retired once the pool reaches minimumIdle connections. Default: 600000 (10 minutes)
* 