```
image_file = open(path, "rb")
# Blindly skip the BMP header.
image_file.seek(54)
r_string = image_file.read(1)
g_string = image_file.read(1)
b_string = image_file.read(1)
image_file.close()
```