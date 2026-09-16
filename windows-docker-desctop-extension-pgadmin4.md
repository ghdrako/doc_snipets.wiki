---
tags:
  - containers
  - docker
---

# Windows docker desctop extension pgadmin4

* https://itnext.io/pgadmin4-docker-desktop-extension-f12f55245377
* https://github.com/marcelo-ochoa/pgadmin4-docker-extension

#### Install from Marketplace

Since Docker Desktop [v4.11.0](https://docs.docker.com/desktop/release-notes/#docker-desktop-4110) PGAdmin4 Extension is available in Marketplace page, just click on + Add Extensions

```
docker extension install mochoa/pgadmin4-docker-extension:6.10.0
```


By clicking on Add New Server you can add PostgreSQL server running at Docker Desktop or externals, the IP for PostgreSQL running in Docker Desktop is available at the menu, Settings -> Resources -> Network -> Docker subnet, in my case is 192.168.65.0/24 so an internal IP for reaching out PostgreSQL containers running in Docker Desktop will be 192.168.65.2, also there is a DNS name which resolve above IP as **host.docker.internal**.


Hostname/address: host.docker.internal

![obraz](https://github.com/user-attachments/assets/9e4714a7-8ca8-4351-8a65-d2e6bc49b2d5)
