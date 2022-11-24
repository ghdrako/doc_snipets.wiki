#### Assigning content to a variable and printing its content
```
VariableName='value'
echo $VariableName
# or
VariableName="value"
echo ${VariableName}
# or
VariableName=value
echo "$VariableName"
```

#### String length
```
${#string} # Identify String Length inside Bash Shell Script

variableName=value
echo ${#variablename}
```

#### Concatenate strings inside Bash Shell using variables
```
var=${var1}${var2}${var3}
# or
var=$var1$var2$var3
# or
var="$var1""$var2""$var3"

# The following will insert "**" between the strings
var=${var1}**${var2}**${var3}
# or
var=$var1**$var2**$var3
# or
var="$var1"**"$var2"**"$var3"

# The following concatenate the strings using space:
var=${var1} ${var2} ${var3}
# or
var="$var1" "$var2" "$var3"
# or
echo ${var1} ${var2} ${var3}

var=$var1 $var2 $var3  # not work !!!
```

#### substring
```
${string:position} # Extract substring from $string at $position
${string:position:length} # Extract $length of characters substring from $string starting from $position
```
Example
```
$ NAME=Baeldung
$ echo ${NAME:6}
ng
$ echo ${NAME:0:4}
Bael
```
#### Pattern Matching
```
if [[ "file.jpg" = *.jpg ]]; then echo "is jpg"; fi
```

#### Pattern Matching - extended globbing
* *(pattern) – matches any number of occurrence of pattern
* ?(pattern) – matches zero or one occurrence of pattern
* +(pattern) – matches one or more occurrence of pattern
* !(pattern) – negates the pattern, matches anything that doesn’t match the pattern

```
$ shopt -s extglob
$ if [[ "file.jpg" = *.jp?(e)g ]]; then echo "is jpg"; fi
```

#### Pattern Matching - regular expression
```
$ if [[ "file.jpg" =~ .*\.jpe?g ]]; then echo "is jpg"; fi
is jpg
```
We can use [Extended Regular Expressions](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap09.html#tag_09_04) here, like when calling [grep](http://man7.org/linux/man-pages/man1/grep.1p.html) with the -E flag. If we use the capture groups, they’ll be stored in the ``BASH_REMATCH`` array variable and can be accessed later.

filename="bash.string.txt"
# Shortest Substring Match
echo ${filename#*.}  # output -> string.txt
echo ${filename%.*}  # output -> bash.string
# Longest Substring Match
echo ${filename##*.} # txt
echo ${filename%%.*} # bash
```

```
${string/pattern/replacement}  # Replace only first match
filename="bash.string.txt"
echo "After Replacement:" ${filename/str*./operations.} # output -> bash.operations.txt


${string//pattern/replacement} # Replace all the matches
filename="Path of the bash is /bin/bash"
echo "After Replacement:" ${filename//bash/sh}  # Path of the sh is /bin/sh
```

```
${string/#pattern/replacement} #  syntax replaces with the replacement string, only when the pattern matches beginning of the $string.
${string/%pattern/replacement} #  syntax replaces with the replacement string, only when the pattern matches at the end of the given $string.

filename="/root/admin/monitoring/process.sh"

echo "Replaced at the beginning:" ${filename/#\/root/\/tmp}  # /tmp/admin/monitoring/process.sh
echo "Replaced at the end": ${filename/%.*/.ksh}             # /root/admin/monitoring/process.ksh

