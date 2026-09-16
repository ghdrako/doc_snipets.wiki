---
tags:
  - data-engineering
  - file-formats
  - storage
---

# Binary file format

#### Logical representation data set
![obraz](https://github.com/user-attachments/assets/55fe1fa9-eb92-4ac4-8610-888ffe338cad)



#### Row storage
![obraz](https://github.com/user-attachments/assets/5d06c7f4-79d1-4872-84c1-2923a53ea2c0)

#### Column storage
![obraz](https://github.com/user-attachments/assets/c32936f1-4baa-4813-a38f-74f9bd2935a4)

Row storage, with its sequential arrangement of data records, is
particularly useful in OLAP and analytical tasks where data aggregation
and precise column selection are paramount. On the other hand,
columnar storage shines in managing precomputed metrics due to its
improved performance, superior compression rates, and potential for
better-informed decision-making during query execution.