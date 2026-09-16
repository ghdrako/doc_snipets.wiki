---
tags:
  - rest
---

# REST API

#### selecting and supporting structured media types
* https://www.iana.org/assignments/media-types/media-types.xhtml
* http://amundsen.com/media-types/collection/

structured media types (SMTs)


Ocena Poziomu Dojrzałości RESTful w skali Richardsona.

[[1]](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) [Richardson Maturity Model](https://martinfowler.com/articles/richardsonMaturityModel.html)

[[2] Web API Design Best Practices - Azure Architecture Center | Microsoft Learn](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

[[3]](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) Książka 'RESTful Java Patterns and Best Practices' - autorka Bhakti Mehta


przyklady niezgodnosci
* Identyfikator zasobu przekazany w JSON zamiast w URI
<img width="865" height="325" alt="image" src="https://github.com/user-attachments/assets/115b5d25-f915-4816-935b-943a10c2f20a" />

* Używanie nazw operacji w URI
<img width="933" height="481" alt="image" src="https://github.com/user-attachments/assets/ed3a65cb-a175-4c9e-9057-ed00b3de7e12" />

* Nie używanie rzeczowników w liczbie mnogiej do nazywania kolekcji zasobów
<img width="846" height="336" alt="image" src="https://github.com/user-attachments/assets/5bc12354-b6c9-45a5-bb20-7ec7bcf4eecc" />

* Użycie niewłaściwej metody HTTP
