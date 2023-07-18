### List
```
x = [5, 3.0, 10, 200.2]
x = ['JupytherNB', 75, None, True, [34, False], 2, 75] 
x[4] = 52
len(x)
y = [9, 0, 4, 2]
print(x + y) # to concatenate two lists, + operator is used
print(y * 3) # to concatenate multiple copies of the same list, * operator is used
z = [y, x]   # to nest lists to create another list
```
#### Slicing
 use a colon to specify the start point (inclusive) and end point (noninclusive) of the sub-list
```
x[0:4] # the last element seen in the output is at index 3
x[:4]
x[4:]
x[-2:]
x[0:4:2] # steps of 2
x[4::-2] # start from the element at index 4 and go backward to the beginning with steps of 2
```
#### Modifing
```
x.append(-23)
x.remove(75)
y.sort() # to sort the element of y
x.insert(2, 10) # insert(pos, elmnt) method inserts the specified elmntat the specified position (pos) and shift the rest to the right
print(x.pop(3)) # pop(pos) method removes (and returns) the element at the specified position (pos)
del x[1] # delete an element from a list by its index
x.pop() # by default the position is -1, which means that it removes the last element
```
#### Coping
* https://docs.python.org/3/library/copy.html

Shallow copies
```
>>>list1 = ['A+', 'A', 'B', 'C+']
>>>list2 = list1
>>>list2.append('D')
>>>print(list2)
>>>print(list1)
['A+', 'A', 'B', 'C+', 'D']
['A+', 'A', 'B', 'C+', 'D']
```
Deep copy
```
>>>list3 = list1[:] # the use of slicing; that is, using [:] we make a deep copy of the entire list1
>>>list3.append('E')
>>>print(list3)
>>>print(list1)
['A+', 'A', 'B', 'C+', 'D', 'E']
['A+', 'A', 'B', 'C+', 'D']


list4 = list1.copy() # the use of copy() method
list4.append('E')
print(list4)
print(list1)

list5 = list(list1) #the use of list() constructor
list5.append('E')
print(list5)
print(list1)
```

### Tuples
```
tuple1 = ('Machine', 'Learning', 'with', 'Python', '1.0.0')
tuple1[0]
tuple1[::2]
len(tuple1)
tuple1 = ('Jupyter', 'NoteBook') # redefine tuple1
tuple2 = tuple1 + ('Good', 'Morning')
```
#### sequence packing
In Python, a sequence of comma separated objects without parentheses is packed
into a tuple. 
```
tuple1 = 'Machine', 'Learning', 'with', 'Python', '1.0.0' # sequence packing
x, y, z, v, w = tuple1 # the use of sequence unpacking
### unpacking the list
list6 = ['Machine', 'Learning', 'with', 'Python', '1.0.0']
x, y, z, v, w = list6
```
if we want to create a one-element tuple, the comma is required
```
tuple3 = 'Machine',
type(tuple3)
```