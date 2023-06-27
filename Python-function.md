### *arg
```
def stringify(*items): 
  print(f"got {items} in {type(items)}")  
  return [str(item) for item in items]
```
all the positional arguments are packed into a tuple object named items. Thus, we can apply any tuple-related techniques to items.
```
def stringify_a(item0, *items):
  print(item0, items)
```
### **kwarg
the variable number of keyword arguments is packed into a single object: dict.
```
def create_report(name, **grades):
  for subject, grade in grades.items():
```
Order placingparameters
```
def example(arg0, arg1, *args, kwarg0, kwarg1, **kwargs):
  pass
```
