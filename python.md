* https://pynative.com/python-exercises-with-solutions/
* https://pynative.com/useful-python-tips-and-tricks-every-programmer-should-know/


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