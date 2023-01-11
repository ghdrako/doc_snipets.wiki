### Grep
```
grep <pattern> a.txt
grep <pattern> a.txt b.txt
grep <pattern> *.txt

grep -r <pattern> ./* # scan files in current dir and subdirs 
```

```
# two command do the same
find dir -name "*.js" | xargs grep "describe"  # better for debug
grep -r --include "*.js" "describe" dir
```

```
git grep "describe"  # grep ignore all files git ignore and match result highlighted in red
```

```
grep -r --color "describe" # match result highlighted in red
```

#### logical AND and logical OR operations
```
grep abc *sh | grep def # matches lines containing abc AND
def
grep abc\|def *sh  # matches lines containing abc OR def

```
### Add context to results
```
grep -n "#" *.md  # add line number in result

grep -A 2 --color "#" *.md # show matched line and two after

grep -B 2 --color "#" *.md # show matched line and two before

grep -C 2 --color "#" *.md # show matched line and two before and after C - context

grep -r -n -C 2 --color "#" *.md 
```

### Pattern - sepecial character
```
grep --color "http." *.md # dot match exacly one character

grep --color "https\?" *.md # s match zero or one time \? - match http and https

grep --color "###\+" *.md # s match one or more times \+ - match  https

grep --color "\.com" *.md # escape - not interprete as special
grep --color "##*" *.md # glob wildcard character
grep --color "(.*)" *.md # glob wildcard character
```
Extended syntax -E - not need escape special character
```
grep --color -E "https?" *.md # s match zero or one time ? - match http and https
grep --color -E "https+" *.md # s match one or more times + - match  https
grep --color  "https+" *.md # withow escaping or flag -E is treat as ordinary char
```
Alternative
```
echo "is grey or gray ?"|grep --color "grey\|gray"
echo "is grey or gray ?"|grep --color -E "grey|gray"
grep --color -rE "grey|gray" /examples
```

Position in the line
```
grep --color "^#" *.md # at the begining of the line match hash(#) 
grep --color ",$" *.md # at the end of the line match comma(,) 
grep --color -r "^import .* from" /examples
```

Class character
```
echo abc123| grep --color "[ab]"
echo abc123| grep --color "[a-z]"
echo abc123| grep --color "[1-3]"
grep --color  "de[a-z]*er" *.md # match developer designer ...
grep --color  "de[[:alpha]]*er" *.md # match developer designer ...
grep --color "[sS]pec" *.md 
```
Grouping using ()
```
grep --color -rE "(grey|gray)\'"  .  # escape single quote to not interprete
grep --color -rE "(grey|gray)(\'|\")#?[[:digital]]+" .
```

Exclude with flag -v
```
find examples/angular -name "*.js" | grep -v "node_modules" 
find examples/angular -name "*.js" | grep -vE "node_modules|Spec" 
```

### Recursive - search in folders
```
# recurisve grep on current folder
grep -R "createEmployee" .
# recursieve grep on .java files
grep -R "createemployee" *.java

# recursive grep on src/ directory
grep -R "createemployee" src/

# recursive grep on directories starts with 'sr'
grep -R "createEmployee" sr*
```