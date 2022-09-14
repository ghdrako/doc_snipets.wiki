Zabbix
Zabbix agent is installed on every host and is running for all infrastructure components. It collects data according to items configured on Zabbix and sends it back to the server.

The platform provides a robust list of [alerts](https://www.virtuozzo.com/application-platform-ops-docs/understanding-alerts/) that will help you ensure availability and quick response time in case of any platform-related emergency. Zabbix uses a flexible notification mechanism that allows configuring preferred delivery methods (email, SMS, Jabber, or custom scripts).

Zabbix monitors the main parameters of the [hardware hosts](https://www.virtuozzo.com/application-platform-ops-docs/private-hardware-hosts/) and [infrastructure components](https://www.virtuozzo.com/application-platform-ops-docs/private-cluster-orchestrator/):

* hardware and infrastructure hosts availability
* services availability (http, ftp, ssh)
* operation system processes
* specific processes inside infrastructure containers
* critical usage of the swap, disk space, CPU
* web monitoring of the user dashboard and JCA (availability, response time, download speed)
* web monitoring critical internal platform parameters (statistics, billing, etc.)
* other kinds of [web monitoring](https://www.zabbix.com/documentation/current/manual/web_monitoring)