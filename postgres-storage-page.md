---
tags:
  - database
  - internals
  - postgres
  - storage
---

# Postgres storage page

The pages 8KB have a defined structure. At the front, there’s the PageHeaderData. This is a 24-byte collection of data about the page. It includes things like the [Write Ahead Log (WAL)](https://www.postgresql.org/docs/current/wal-intro.html) Log Sequence Number (LSN) for the latest write to the page, an offset to where the free space within the page starts and other information about the data on the page. Next You get a set of Item ID values. These are long term pointers to the data and include information like how long the piece of data is and where it’s located.Data is written backwards on the page, so the free space and offset needed to find it are opposite the set of ID pointers to the data itself.The final bit of the page, Special Space, isn’t used by tables. It’s generally used by [indexes](https://www.red-gate.com/simple-talk/databases/postgresql/exploring-postgresql-indexes/) to define storage, linked lists, and other things like that, depending on the index type.

<img width="763" height="343" alt="obraz" src="https://github.com/user-attachments/assets/6a44fb76-167f-4c9a-b57a-9f2dd5dffbe7" />



