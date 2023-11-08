### Associative Arrays - since  Bash 4 was released

#### Declare
```
declare -A myhash # MUST do this, or `local -A` or `readonly -A`
```

#### Bash map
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