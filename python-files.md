Yyp of files:
* csv  RFC4180
* tsv
* fixed-size
* json
* xml

#### Open and close
```
with open("file.txt","r") as file:    # using Context Manager
  print("file name:" + file.name)
  print("encoding:" + file.encoding)
  print("mode:" + file.mode)
  print("is closed:" + str(file.closed))
  file.close()
  print("is closed:" + str(file.closed))
```

#### reading
```
with open("file.txt","r") as file: 
  content = file.read()    # calosc pliku 
  line = file.readline()   # jedna linie
  lines = file.readlines() # read all lines into array object
  pprint(lines)
```
Iterate over file object
```
with open("file.txt","r") as file:
  for line in file:
    print(line)
    cols = line.split(sep=',')
    print(cols[0])
```



```
file.seek(0)  # go to beginning of file
```
### csv
```
import csv
from pprint import pprint

with open("people.txt",newline='') as csvfile:
  person = csv.reader(csv.file,delimiter=',',quotechar='"')
  next(person)
  for row in person:
    pprint(row)

```

