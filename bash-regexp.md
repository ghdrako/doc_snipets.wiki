* http://molk.ch/tips/gnu/bash/rematch.html

#### Globbing vs. Regular Expressions:
Bash supports both globbing (pattern matching with '*' and `?`,`+`,`!`) and regular expressions.
* https://github.com/ghdrako/doc_snipets/wiki/bash-string

#### Pattern Matching in Bash
```
[[ string =~ regex ]]
```
```
input="Hello123"
if [[ "$input" =~ ^[A-Za-z]+$ ]]; then
echo "Input contains only letters."
fi
```
```
if ! [[ "${filename}" =~ [^\.]+\.html$ ]]; then
  echo -e "\n\"${filename}\": must have .html extension" >&2
  exit 42
fi
```


#### BASH_REMATCH Array
```
[[ "abcdef" =~ (b)(.)(d)e ]]

# Now:
#   BASH_REMATCH[0]=bcde
#   BASH_REMATCH[1]=b
#   BASH_REMATCH[2]=c
#   BASH_REMATCH[3]=d 
```
```
# 
[[ "/home/jcdusse/index.html" =~ ^(.*)/(.*)\.(.*)$ ]]; echo
${BASH_REMATCH[@]}

# Now:
#   BASH_REMATCH[0]=/home/jcdusse/index.html
#   BASH_REMATCH[1]=/home/jcdusse
#   BASH_REMATCH[2]=index
#   BASH_REMATCH[3]=html
```
#### Extract the base filename
```
if [[ "abc/def/test.html" =~ .*/(.+)\..* ]]; then
  echo "${BASH_REMATCH[1]}"
fi
# outputs "test"
```

#### Extract the value of an XML element attribute
```
line='<something att1="value1" />'
if [[ "${line}" =~ att1=\"([^\"]*)\" ]]; then
  echo "${BASH_REMATCH[1]}"
fi
```
#### Extract application version
extract_app_version(){
        [[ $1 =~ ([0-9]+)(-|\.)([0-9]+)(-|\.)([0-9]+) ]]
    local major_version="${BASH_REMATCH[1]}"
    local minor_version="${BASH_REMATCH[3]}"
    local patch_version="${BASH_REMATCH[5]}"

    echo "$major_version $minor_version $patch_version"
}
```

```
str='release-2.15-5'; 
re='[0-9]+\.[0-9]+'; 
if [[ $str =~ $re ]]; 
then echo "${BASH_REMATCH[0]}"; 
fi;
```
