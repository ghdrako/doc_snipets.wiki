```
image_file = open(path, "rb")
# Blindly skip the BMP header.
image_file.seek(54)
while True:
  r_string = image_file.read(1)
  g_string = image_file.read(1)
  b_string = image_file.read(1)
  if len(r_string) == 0:
    # This is expected to happen when we've read everything.
    break
   if len(g_string) == 0:
    break
   if len(b_string) == 0:
    break

image_file.close()
```
```
def set_bit(v, index, x):
  """Set the index:th bit of v to 1 if x is truthy, else to 0, and return the new value."""
  mask = 1 << index   # Compute mask, an integer with just bit 'index' set.
  v &= ~mask          # Clear the bit indicated by the mask (if x is False)
  if x:
    v |= mask         # If x was True, set the bit indicated by the mask.
  return v            # Return the result, we're done.

>>> set_bit(7, 3, 1)
15
>>> set_bit(set_bit(7, 1, 0), 3, 1)
13
```

A bytearray in python is an array of bytes that can hold data in a machine readable format