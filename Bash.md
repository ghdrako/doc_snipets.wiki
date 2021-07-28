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

### AWK
```
awk -F',' '{print $17,$15,$18,$16}' flightdelays.csv # select and change order of column
awk -F',' '{print $17"___"$15"---"$18","$16}' flightdelays.csv |head
cut -d',' -f15 flightdelays.csv |awk '{sss+=$1} END {print sss}' # sum
```


***
## Expantion
### Parameter expansion ${ }:
Parameter Expansion gets a value from a variable. It "expands" or prints the value. During the expansion time the value or parameter can be modified.
```
# Parameter expansion ${ }:
echo ${Variable} # => Some string
# String substitution in variables
echo ${Variable/Some/A} # => A string   # This will substitute the first occurrence of "Some" with "A"

# Substring from a variable
Length=7
echo ${Variable:0:Length} # => Some st # This will return only the first 7 characters of the value
echo ${Variable: -5} # => tring # This will return the last 5 characters (note the space before -5)

# String length
echo ${#Variable} # => 11

# Default value for variable
echo ${Foo:-"DefaultValueIfFooIsMissingOrEmpty"}  # => DefaultValueIfFooIsMissingOrEmpty # This works for null (Foo=) and empty string (Foo=""); zero (Foo=0) returns 0.
# Note that it only returns default value and doesn't change variable value.
```
### # Brace Expansion { }
Used to generate arbitrary strings
```
echo {1..10} # => 1 2 3 4 5 6 7 8 9 10
echo {a..z} # => a b c d e f g h i j k l m n o p q r s t u v w x y z
# This will output the range from the start value to the end value
```