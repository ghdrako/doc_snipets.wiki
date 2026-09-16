---
tags:
  - zabbix
---

# Zabbix

Zabbix

### Architecture
* [Zabbix server](https://www.zabbix.com/documentation/6.0/ua/manual/concepts/server) is the central component to which agents report availability and integrity information and statistics. The server is the central repository in which all configuration, statistical and operational data are stored.
* Database storage - alternatives are PostgreSQL and MySQL
* Web interface - is part of Zabbix server, and usually (but not necessarily) runs on the same physical machine as the one running the server.
* [Zabbix proxy](https://www.zabbix.com/documentation/6.0/ua/manual/concepts/proxy) can collect performance and availability data on behalf of Zabbix server. A proxy is an optional part of Zabbix deployment
* [Zabbix agent](https://www.zabbix.com/documentation/6.0/ua/manual/concepts/agent)s are deployed on monitoring targets to actively monitor local resources and applications and report the gathered data to Zabbix server. Since Zabbix 4.4, there are two types of agents available: the Zabbix agent (lightweight, supported on many platforms, written in C) and the [Zabbix agent 2](https://www.zabbix.com/documentation/6.0/ua/manual/concepts/agent) (extra-flexible, easily extendable with plugins, written in Go).

Zabbix agent is installed on every host and is running for all infrastructure components. It collects data according to items configured on Zabbix and sends it back to the server.

The platform provides a robust list of [alerts](https://www.virtuozzo.com/application-platform-ops-docs/understanding-alerts/) that will help you ensure availability and quick response time in case of any platform-related emergency. Zabbix uses a flexible notification mechanism that allows configuring preferred delivery methods (email, SMS, Jabber, or custom scripts).

### Data flow
* In order to create an item that gathers data you must first create a host.
* You must first have an item to create a trigger
* You must have a trigger to create an action

The Zabbix server will acquire data from Zabbix proxies, the proxies will acquire data from all the Zabbix agents connected to it, all the data will be stored on a dedicated RDBMS, and the frontend will be exposed with a web interface to the users. Looking at the technologies used, we see that the web interface is written in PHP and that the server, proxies, and agents are written in C.

Zabbix monitors the main parameters of the [hardware hosts](https://www.virtuozzo.com/application-platform-ops-docs/private-hardware-hosts/) and [infrastructure components](https://www.virtuozzo.com/application-platform-ops-docs/private-cluster-orchestrator/):
* hardware and infrastructure hosts availability
* services availability (http, ftp, ssh)
* operation system processes
* specific processes inside infrastructure containers
* critical usage of the swap, disk space, CPU
* web monitoring of the user dashboard and JCA (availability, response time, download speed)
* web monitoring critical internal platform parameters (statistics, billing, etc.)
* other kinds of [web monitoring](https://www.zabbix.com/documentation/current/manual/web_monitoring)

**Zabbix proxy** is a process that may collect monitoring data from one or more monitored devices and send the information to the Zabbix server, essentially working on behalf of the server. All collected data is buffered locally and then transferred to the Zabbix server the proxy belongs to.

In the latest release of Zabbix, Prometheus integration is available out of the box. It allows us to easily collect and parse metrics from collectors.

W Zabbixie trigger (wyzwalacz) to reguła, która na podstawie danych zebranych przez itemy (np. CPU, pamięć, stan usługi) decyduje, czy wystąpił stan „problemowy”. Gdy wyrażenie triggera zwróci wartość TRUE, generowane jest zdarzenie (event) i – jeśli jest skonfigurowana akcja – wysyłane powiadomienie.

Budowa triggera
*  Nazwa
  * Opisowa nazwa stanu, np.
```
Wysokie obciążenie CPU na {HOST.NAME} 
```
Możesz użyć wbudowanych makr ({HOST.NAME}, {ITEM.LASTVALUE} itp.).

* Wyrażenie (Expression)
  * Składnia opiera się na:
```
{<host or template>:<key>.<function>(<args>).<operator>(<value>)}
    <host or template> – nazwa hosta lub szablonu,
    <key> – klucz itemu, np. system.cpu.load[percpu,avg1],
    <function> – funkcja agregująca, np. last(), avg(5m), min(),
    <operator> – =, >, <, >=, <=, <>,
    <value> – wartość progowa.
```
Przykład:
```
    {Template OS Linux:system.cpu.load[percpu,avg1].avg(5m)}>2
```
    — jeśli średnie obciążenie CPU w ciągu ostatnich 5 min przekroczy 2, trigger przejdzie w stan PROBLEM.

* Severity (Poziom ważności)
  *  Wybierz spośród: Not classified, Information, Warning, Average, High, Disaster.
  *  Dzięki temu łatwo filtrować i zarządzać powiadomieniami.

*  Dependencies (Zależności)
  *  Pozwalają unikać „burzy” powiadomień: np. trigger o utracie łączności do hosta (ping) może być predefiniowany jako nadrzędny, a pozostałe trigger’y jako zależne – w razie braku odpowiedzi hostu nie dostaniesz dodatkowych alertów o usługach.

