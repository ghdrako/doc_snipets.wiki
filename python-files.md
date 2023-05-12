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