---
tags:
  - backend
  - java
  - jvm
---

# Java spring data

Spring Data offers two main options for integrating applications with a relational
database over the JDBC driver: 
* Spring Data JDBC and 
* Spring Data JPA.

Spring Data JPA (https://spring.io/projects/spring-data-jpa) is the most-used module
in the Spring Data project. It’s based on the Java Persistence API (JPA), a standard
specification included in Jakarta EE (previously known as Java EE). Hibernate is the
most popular implementation. It’s a robust and battle-tested object-relational
mapping (ORM) framework for managing data persistence in Java applications.
Hibernate provides many useful features, but it’s also a complex framework. If you’re
not aware of aspects like persistence context, lazy loading, dirty checking, or
sessions, you might face issues that will be hard to debug without a sound familiarity
with JPA and Hibernate.

Spring Data JDBC (https://spring.io/projects/spring-data-jdbc) is a more recent
addition to the Spring Data family. It integrates with relational databases following
the domain-driven design (DDD) concepts like aggregates, aggregate roots, and
repositories. It’s lightweight, simpler, and an excellent choice for microservices where
domains are usually defined as bounded contexts (another DDD concept). It gives
developers more control over SQL queries and allows the use of immutable entities.
Being a simpler alternative to Spring Data JPA, it’s not a drop-in replacement for
every scenario, since it doesn’t provide all the features offered by JPA. 



```
dependencies {
...
implementation 'org.springframework.boot:spring-boot-starter-
data-jdbc'
runtimeOnly 'org.postgresql:postgresql'
}
```
application.yml
```
spring:
  datasource:
    username: user
    password: password
    url: jdbc:postgresql://localhost:5432/polardb_catalog
```

Opening and closing database connections are relatively
expensive operations, so you don’t want to do that every time
your application accesses data. The solution is connection
pooling: the application establishes several connections with the
database and reuses them, rather than creating new ones for
each data access operation. This is a considerable performance
optimization.
Spring Boot uses HikariCP for connection pooling, and you can
configure it from the application.yml file. You want to configure at
least a connection timeout
(spring.datasource.hikari.connection-
timeout) and a maximum number of connections in the pool
(spring.datasource.hikari.maximum-pool-
size), because these both affect application resilience and
performance.

HikariCP analysis of pool sizing (https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing
```
spring:
  datasource:
    username: user
    password: password
    url: jdbc:postgresql://localhost:5432/polardb_catalog
    hikari:
      connection-timeout: 2000
      maximum-pool-size: 5
```
