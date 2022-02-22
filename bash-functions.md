```
function_name () {
  commands
}
```
```
function_name () { commands; }
```
```
function function_name {
  commands
}
```
```
function function_name { commands; }
```

```
hello_world () {
   echo 'hello, world'
}

hello_world
```
### Variables Scope

```
var1='A'
var2='B'
my_function () {
  local var1='C'
  var2='D'
  echo "Inside function: var1: $var1, var2: $var2"
}

echo "Before executing function: var1: $var1, var2: $var2"

my_function

echo "After executing function: var1: $var1, var2: $var2"

#Output:
#Before executing function: var1: A, var2: B
#Inside function: var1: C, var2: D
#After executing function: var1: A, var2: D
```
### Return Values
```
my_function () {
  echo "some result"
  return 55
}

my_function
echo $?

#Output:
#some result
#55


my_function () {
  func_result="some result"
}

my_function
echo $func_result

#Output:
#some result

my_function () {
  local func_result="some result"
  echo "$func_result"
}

func_result="$(my_function)"
echo func_result

#Output:
#some result
```
### Passing Arguments to Bash Functions

* The passed parameters are $1, $2, $3 … $n, corresponding to the position of the parameter after the function’s name.
* The $0 variable is reserved for the function’s name.
* The $# variable holds the number of positional parameters/arguments passed to the function.
* The $* or $@ variable holds all positional parameters/arguments passed to the function.
```
#!/bin/bash

greeting () {
  echo "Hello $1"
}

greeting "Joe"

Output
Hello Joe
```

### Functions
```
# Definition:
function foo ()
{
    echo "Arguments work just like script arguments: $@"
    echo "And: $1 $2..."
    echo "This is a function"
    return 0
}
# Call the function `foo` with two arguments, arg1 and arg2:
foo arg1 arg2
# => Arguments work just like script arguments: arg1 arg2
# => And: arg1 arg2...
# => This is a function

# or simply
bar ()
{
    echo "Another way to declare functions!"
    return 0
}
# Call the function `bar` with no arguments:
bar # => Another way to declare functions!

# Calling your function
foo "My name is" $Name
```


# Passing function as argument
```
function x()      { echo "Hello world";          }
function around() { echo before; $1; echo after; }

around x
```

```
function x()      { echo "x(): Passed $1 and $2";  }
function around() { echo before; "$@"; echo after; }
around x 1st 2nd

-- print
before
x(): Passed 1st and 2nd
after
```

```
function x() {
  echo "Hello world"
}

function around() {
  echo "before"
  var=$($1)
  echo "after $var"
}

around x
```