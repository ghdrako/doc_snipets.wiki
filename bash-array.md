Array: An array is a numbered list of strings: It maps integers to strings. 
```
$ files=(~/*.jpg); cp "${files[@]}" /backups/
```

## Array
```
breeds=(husky setter "border collie" chiwawa)
breeds[0]
breeds[1]
${#breeds[@]} #total number of items

array0=(one two three four five six) # Declare an array with 6 elements
echo $array0 # => "one"              # Print first element
echo ${array0[0]} # => "one"         # Print first element
echo ${array0[@]} # => "one two three four five six" # Print all elements
echo ${#array0[@]} # => "6"          # Print number of elements
echo ${#array0[2]} # => "5"          # Print number of characters in third element
echo ${array0[@]:3:2} # => "four five" # Print 2 elements starting from forth
for i in "${array0[@]}"; do            # Print all elements. Each of them on new line.
    echo "$i"
done
```



### Declare
```
declare -a arr
local -a arr
readonly -a arr
arr=(Hello World)
mylist=() 
mylist[0]=foo
mylist\+=(bar) # push to list element
```
```
names=("Bob" "Peter" "$USER" "Big Bad John")

# Specify explicit indexes
names=([0]="Bob" [1]="Peter" [20]="$USER" [21]="Big Bad John")
names[0]="Bob"

# fill an array with filenames using Globs
photos=(~/"My Photos"/*.jpg)
$ files=$(ls)    # BAD, BAD, BAD!
$ files=($(ls))  # STILL BAD!
$ files=(*)      # Good!

names=('Alex' 'Ada' 'Alexandra')
names+=('Soto') # Appends element
unset names[3] # Removes element
echo ${names[0]} # Alex
echo ${names[@]} # Alex Ada Alexandra
echo ${#names[@]} # 3 
```
```
  arr[0]=Hello
  arr[1]=World
```
### Delete
```
unset -v array # Erase an array
unset -v array[@] # Completely erases the array, array .
unset -v array[*]
unset -v array[i]  # Erases the i th array value from array .
```

# Refer to array item
```
 echo ${arr[0]} ${arr[1]}  # The braces are required to avoid conflicts with pathname expansion
```
```
  ${arr[*]}         # All of the items in the array
  ${!arr[*]}        # All of the indexes in the array
  ${#arr[*]}        # Number of items in the array
  ${#arr[0]}        # Length of item zero
```

#### Print all elements from a plain array:
The ``declare -p`` command prints the contents of one or more variables.
```
$ declare -p myfiles
declare -a myfiles='([0]="/home/wooledg/.bashrc" [1]="billing codes.xlsx" [2]="hello.c")'
```
print the array using printf
```
$ printf '%s\n' "${myfiles[@]}"
/home/wooledg/.bashrc
billing codes.xlsx
hello.c
```
```
$ for file in "${myfiles[@]}"; do
>     cp "$file" /backups/
> done`
```

```
for i in "${names[@]}"; do
  echo "Hello $i"
done
```
Print keys and values of all elements from a key/value array:
```
for key in "${!score[@]}"; do
  echo $key
done
for val in "${score[@]}"; do
  echo $val
done
```

Good Practice:
Always quote your array expansions properly, just like you would your normal parameter expansions.
Use ``"${myarray[@]}"`` to expand all your array elements and ONLY use ``"${myarray[*]}"`` when you want to merge all your array elements into a single string.


### Expanding Inddexes
 You may need to refer to multiple elements at the same time, or refer to the same index in multiple arrays at the same time. In these cases, it's better to expand the array indexes, instead of the array values. 
```
$ first=(Jessica Sue Peter)
$ last=(Jones Storm Parker)
$ for i in "${!first[@]}"; do
> echo "${first[i]} ${last[i]}"
> done
Jessica Jones
Sue Storm
Peter Parker
```
``"${!arrayname[@]}"`` expands to a list of the indices of an array, in sequential order. 

 Let's suppose we want to process an array two elements at a time, and let's also suppose we know this array can't be sparse. Then: 
```
$ a=(a b c q w x y z)
$ for ((i=0; i<${#a[@]}; i+=2)); do
> echo "${a[i]} and ${a[i+1]}"
> done
```
### Sparse Arrays
```
$ nums=(zero one two three four)
$ nums[70]="seventy"
$ unset 'nums[3]'
$ declare -p nums
declare -a nums='([0]="zero" [1]="one" [2]="two" [4]="four" [70]="seventy")'
```
 This can be useful if you want to re-index an array to remove all of the gaps:
```
$ array=("${array[@]}")      # This re-creates the indexes with no gap.
```


### Output
```
declare -a mylist=([0]="foo" [1]="bar" [2]="baz" [3]="one" [4]="two" [5]="three four")
${mylist[@]}   = foo|bar|baz|one|two|three|four|
${mylist[*]}   = foo|bar|baz|one|two|three|four|
"${mylist[@]}" = foo|bar|baz|one|two|three\ four|
"${mylist[*]}" = foo\ bar\ baz\ one\ two\ three\ four|        # But this is broken!

foreach "${!mylist[@]}":
       Element: 0; value: foo
       Element: 1; value: bar
       Element: 2; value: baz
       Element: 3; value: one
       Element: 4; value: two
       Element: 5; value: three four

But don't do this: ${mylist[*]}
       Element: foo; value: foo
       Element: bar; value: foo
       Element: baz; value: foo
       Element: one; value: foo
       Element: two; value: foo
       Element: three; value: foo
       Element: four; value: foo

Start from element 3 and show a slice of 2 elements:
one|two|

Shift FIRST element [0] (dumped before and after):
declare -a mylist=([0]="foo" [1]="bar" [2]="baz" [3]="one" [4]="two" [5]="three four")
declare -a mylist=([0]="bar" [1]="baz" [2]="one" [3]="two" [4]="three four")

Pop LAST element (dumped before and after):
declare -a mylist=([0]="bar" [1]="baz" [2]="one" [3]="two" [4]="three four")
declare -a mylist=([0]="bar" [1]="baz" [2]="one" [3]="two")

Delete element 2 using unset (dumped before and after):
declare -a mylist=([0]="bar" [1]="baz" [2]="one" [3]="two")
declare -a mylist=([0]="bar" [1]="baz" [3]="two
```