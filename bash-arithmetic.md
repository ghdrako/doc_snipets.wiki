---
tags:
  - bash
  - scripting
  - shell
  - syntax
---

# Bash arithmetic

Notacja (( pozwala rozwijać wyrażenia arytmetyczne

```
a=(( 2 + 3)) 
let a=2+3
(( COUNT++ )) 

(( COUNT>1 )) && echo "Liczba większą od 1"
```
Zmienne w (( podaje się bez $ bo są używane do operowana na parametrach
