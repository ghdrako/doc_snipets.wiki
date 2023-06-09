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