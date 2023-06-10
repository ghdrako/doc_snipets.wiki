* https://pynative.com/python-exercises-with-solutions/
* https://pynative.com/useful-python-tips-and-tricks-every-programmer-should-know/
* https://realpython.com/
* https://developers.google.com/edu/python?hl=pl
* https://pypi.org/ - Python Package Index
* https://peps.python.org/pep-0008/ - Python Enhancement Proposals
* https://docs.python.org/3/ - dokumentacja Pythona (wersja bieżąca)
* https://docs.python.org/3.10/ - dokumentacja Pythona (wersja 3.10)




```
b,a = a,b

divmod(20,8)
t=[20,8]
divmod(*t) # rozpakowanie sekwencji *
quotient,remainder = divmod(*t)
a,b,*rest = range(5)
a,*body,c,d = range(5)
*head,b,c,d = range(5)
[record]=query_returning_single_row()
[[field]]=query_returning_single_row_with_single_value()
(record,),=query_returning_single_row()
((field,),)=query_returning_single_row_with_single_value()

```


#### Convert string to number
```
>>> float("3.25")
3.25
>>> float("-2")
-2.0
>>> int("-5")
-5
>>> int("123")
123
```
```
def cast_number(number_str):
  try:
    casted_number = float(number_str)
  except ValueError:
    print(f"Couldn't cast {repr(number_str)} to a number")
  else:
    print(f"Casting {repr(number_str)} to {casted_number}")

>>> cast_number("1.5")
Casting '1.5' to 1.5
>>> cast_number("2.3a")
Couldn't cast '2.3a' to a number
```

```
assert "Homework".isalpha() == True
assert "Homework123".isalpha() == False
assert "123".isnumeric() == True
assert "a123".isnumeric() == False
assert "3.5".isnumeric() == False # Strings that represent floats won’t pass the isnumeric check
assert "-2".isnumeric() == False # Strings that represent negative integers won’t pass the isnumeric check
# Empty strings are evaluated as False with isnumeric 
```

### String join
```
tasks = ["Homework", "Grocery", "Laundry", "Museum Trip", "Buy Furniture"]
note = ", ".join(tasks)
print("Remaining Tasks:", note)
# output: Remaining Tasks: Homework, Grocery, Laundry, Museum Trip, Buy Furniture
```

### Splitting strings to create a list of strings
```
task_data = """1001,Homework,5
1002,Laundry,3
1003,Grocery,4"""  # triple-quoted string that expands multiple lines


processed_tasks = []
for data_line in task_data.split("\n"):
  processed_task = data_line.split(",")
  processed_tasks.append(processed_task)
print(processed_tasks)
# output the following line:
[['1001', 'Homework', '5'], ['1002', 'Laundry', '3'], ['1003', 'Grocery', '4']]
```

### Lists
Description| Operation | Item in the list
--------- | ----------- | ------
Creating a list | numbers = [1, 2, 3] | [1, 2, 3]
Inserting an item at specified index | numbers.insert (0, 0) | [0, 1, 2, 3]
Appending an item to the end | numbers.append (4) | [0, 1, 2, 3, 4]
Extending the list with multiple items | numbers.extend ([5, 6, 7]) | [0, 1, 2, 3, 4, 5, 6, 7]
Removing an item by specifying the value | numbers.remove (5) | [0, 1, 2, 3, 4, 6, 7]
Removing an item at specified index | del numbers [3] | [0, 1, 2, 4, 6, 7]

Lists’ remove method deletes only the first matching item. When you’re removing an item that isn’t in the list , you encounter a ValueError 