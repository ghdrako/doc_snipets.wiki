---
tags:
  - spring
---

# Spring Cloud Config

* https://cloud.spring.io/spring-cloud-config/reference/html/
* https://learn.microsoft.com/pl-pl/azure/spring-apps/how-to-config-server

Spring Cloud Config is Spring's client/server approach for storing and serving distributed configurations across multiple applications and environments.

This configuration store is ideally versioned under Git version control and can be modified at application runtime.
```
$ cd spring-cloud-config-server
$ ../mvnw spring-boot:run
```

```
$ curl localhost:8888/foo/development
{"name":"foo","label":"master","propertySources":[
  {"name":"https://github.com/scratches/config-repo/foo-development.properties","source":{"bar":"spam"}},
  {"name":"https://github.com/scratches/config-repo/foo.properties","source":{"foo":"bar"}}
]}
```

[Git Backend](https://cloud.spring.io/spring-cloud-config/reference/html/#_git_backend)

The default implementation of EnvironmentRepository uses a Git backend, which is very convenient for managing upgrades and physical environments and for auditing changes. To change the location of the repository, you can set the spring.cloud.config.server.git.uri configuration property in the Config Server (for example in application.yml).


The HTTP service has resources in the following form:
```
/{application}/{profile}[/{label}]
/{application}-{profile}.yml
/{label}/{application}-{profile}.yml
/{application}-{profile}.properties
/{label}/{application}-{profile}.properties
```
