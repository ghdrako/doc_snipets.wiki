https://www.terraform.io/docs/configuration/functions.html.


**terraform console**

by using the Terraform console, you can test all the Terraform functions.

the Terraform console never makes any changes to the state file. If you have opened a terminal in the current directory where you have the Terraform configuration file, then it will load the current state so that you get access to the state data and you can test functions accordingly.


### lookup
lookup retrieves the value of a single element from a map, given its key. If the given key does not exist, the given default value is returned instead.
```
lookup(map, key, default)
```
```
> lookup({a="ay", b="bee"}, "a", "what?")
ay
> lookup({a="ay", b="bee"}, "c", "what?")
what?
```
