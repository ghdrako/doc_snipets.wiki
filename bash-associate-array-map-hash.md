### Associative Arrays - since  Bash 4 was released

#### Declare
```
declare -A myhash # MUST do this, or `local -A` or `readonly -A`
```

#### Assign
```
# Assign to it, note no "+"
###myhash=(bar) # Error: needs subscript when assigning associative array
myhash[a]='foo' # Insertion 1, not 0...sort of
myhash[b]='bar' # Insertion 2
myhash[c]='baz' # Insertion 3
myhash[d]='three' # 4 Different than our list example
myhash[e]='four' # Insertion 5, note, not 4
myhash[f]='five by five' # 6 Note spaces
myhash[g]='six' # Insertion 7
# OR
#myhash=([a]=foo [b]=bar [c]=baz [d]="three" [e]="four" [f]="five by five" [g]="six")
```

```
declare -a score
score[alex]="1"
score[edson]="2"
score[sebi]="3"
unset score[alex] # Delete alex entry
echo ${!score[@]} # alex edson sebi
echo ${score[@]} # 2 1 3
echo ${#score[@]} # 3
```



```
$ declare -A fullNames
$ fullNames=( ["lhunath"]="Maarten Billemont" ["greycat"]="Greg Wooledge" )
$ echo "Current user is: $USER.  Full name: ${fullNames[$USER]}."
Current user is: lhunath.  Full name: Maarten Billemont.
```
We can print the contents of an associative array very much like we did with regular arrays:
```
$ declare -A dict
$ dict[astro]="Foo Bar"
$ declare -p dict
declare -A dict='([astro]="Foo Bar")'
```
With the same syntax as for indexed arrays, you can iterate over the keys (indices) of associative arrays:
```
$ for user in "${!fullNames[@]}"
> do echo "User: $user, full name: ${fullNames[$user]}."; done
User: lhunath, full name: Maarten Billemont.
User: greycat, full name: Greg Wooledge.
```