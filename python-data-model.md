---
tags:
  - programming
  - python
---

# Python data model

```
s.count(x) # zliczenie wystapienie x w sekwencji s
len(s)
collection.namedtuple  #  do konstrukcji prostej klasy z atrybutami bez metod - jak rekord w bazie
import collection
Card = collection.namedtuple('Card',['rank','suit'])

from random import choice
choice(s)
```

### dunder methods
```
__getitem_
__len__
__repr__
```