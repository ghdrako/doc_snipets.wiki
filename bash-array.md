# Declare
```
declare - a arr
local - a arr
readonly - a arr
arr=(Hello World)
mylist=() 
mylist[0]=foo
mylist\+=(bar) # push to list element
```
```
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

Print all elements from a plain array:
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