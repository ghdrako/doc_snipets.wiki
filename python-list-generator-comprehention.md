## list comprehention
Wyrazenia listowe moga byc uzyte tylko do budowy list
### cartesian product
```
colors = ['black,'white']
size = ['S','M','L']
tishorts=[(color,szie) for color in colors 
                       for size in sizes]
```

## generator comprehention
```
symbols='$#@!'
tuple(ord(symbol) for symbol in symbols)

import array
array.array('I',(ord(symbol) for symbol in symbols))  # pierwszy argument definjuje typ do przechowywania
```