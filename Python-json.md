JSON data is structured as JSON objects in the form of key-value pairs scoped by a pair of curly braces, such as ``{"title": "Laundry", "desc": "Wash clothes", "urgency": 3}``. JSON objects require their keys to be only strings, and this require-ment allows the standard communication between different systems. The values include strings and integers, but JSON supports other data types, including Boolean, arrays (like list in Python), and objects.

**JSON strings must be enclosed only in double quotes.**

Python strings can use single or double quotes

JSON supports nested data structures. A JSON object can hold another JSON object, for example. An array can be a list of any supported data types, including objects. Following are some examples:
``` 
embedded object: {"one": {"one": 1}, "two": {"two": 2}} 
array of strings: ["one", "two", "three"]
```
 JSON | Python
---- | ----
String: "one" | str "one"
Number, integer: 123 | int: 123 
Number, real: 2.5 | float: 2.5 
Boolean: true | bool: True 
Array: [1, 2] | list: [1, 2] 
Object: {''one'': 1} | dict: {''one'': 1}
Null: null | NoneType: None

  :