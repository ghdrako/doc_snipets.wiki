* https://mywiki.wooledge.org/BashGuide


### Bash header
```  
#!/usr/bin/env bash   
```

### Reload shell after change in configuration 
```
exec -l $SHELL
```
..usually as an alternative to:
```
source ~/.profile
```
running the $SHELL -l command would "apply" those changes. Running source ~/.profile would do so similarly without starting a new shell, except any variables or functions in your config that are not overwritten will remain set as they were initially.


Parameter Name | Usage | Description
-- | -- | --
0 | "$0" | Contains the name, or the path, of the script.  This is not always reliable.
1 2 etc. | "$1" etc. | Positional Parameters contain the arguments that were passed to the current script or function.
\* | "$*" | Expands to all the words of all the positional  parameters.  Double quoted, it expands to a single string containing  them all, separated by the first character of the IFS variable (discussed later).
\@ | "$@" | Expands to all the words of all the positional  parameters.  Double quoted, it expands to a list of them all as  individual words.
\# | $# | Expands to the number of positional parameters that are currently set.
\? | $? | Expands to the exit code of the most recently completed foreground command.
\$ | $ | Expands to the PID (process ID number) of the current shell.
\! | $! | Expands to the PID of the command most recently executed in the background.
\_ | "$_" | Expands to the last argument of the last command that was executed.


### Built-in variables:
```
echo "Last program's return value: $?"
echo "Script's PID: $$"
echo "Number of arguments passed to script: $#"
echo "All arguments passed to script: $@"
echo "Script's arguments separated into different variables: $1 $2..."
echo "I'm in $(pwd)" # execs `pwd` and interpolates output
echo "I'm in $PWD" # interpolates the variable
```

Variables that the shell provides for you:
* ``BASH_VERSION``: Contains a string describing the version of Bash.
* ``HOSTNAME``: Contains the hostname of your computer, I swear. Either short or long form, depending on how your computer is set up.
* ``PPID``: Contains the PID of the parent process of this shell.
* ``PWD``: Contains the current working directory.
* ``RANDOM``: Each time you expand this variable, a (pseudo)random number between 0 and 32767 is generated.
* ``UID``: The ID number of the current user. Not reliable for security/authentication purposes, alas.
* ``COLUMNS``: The number of characters that fit on one line in your terminal. (The width of your terminal in characters.)
* ``LINES``: The number of lines that fit in your terminal. (The height of your terminal in characters.)
* ``HOME``: The current user's home directory.
* ``PATH``: A colon-separated list of paths that will be searched to find a command, if it is not an alias, function, builtin command, or shell keyword, and no pathname is specified.
* ``PS1``: Contains a string that describes the format of your shell prompt.
* ``TMPDIR``: Contains the directory that is used to store temporary files (by the shell). 

### Variable Types
* Array: declare -a variable: The variable is an array of strings.
* Associative array: declare -A variable: The variable is an associative array of strings (bash 4.0 or higher).
* Integer: declare -i variable: The variable holds an integer. Assigning values to this variable automatically triggers Arithmetic Evaluation.
* Read Only: declare -r variable: The variable can no longer be modified or unset.
* Export: declare -x variable: The variable is marked for export which means it will be inherited by any child process. 




### Inject .env into your bash session/environment
```
export $(cat .env | xargs)
```

### Reading a value from input:
```
echo "What's your name?"
read Name # Note that we didn't need to declare a new variable
echo Hello, $Name!
date | tee file1 file2
uptime | tee -a file2
```
```
read -p "Are you sure you want to merge 'develop' into 'staging'? (y/N)" -n 1 -r
echo # we like having a new line

if [[ $REPLY =~ ^[Yy]$ ]]
then
  git merge develop --ff-only
  git push
fi

```

### Default value
```
A=${A:-hello} # if A is undefined or empty set hello

FOO="${VARIABLE:-default}"  # If variable not set or null, use default.
# If VARIABLE was unset or null, it still is after this (no assignment done).

FOO="${VARIABLE:=default}"  # If variable not set or null, set it to default.
```

### Redirection
```
exec > filename # redirects stdout to the designated file
command &> filename # redirects both the stdout and the stderr of command to filename
command > file 2>&1 # sa above

ls > dirlist 2>&1   # direct both standard output and standard error to the file dirlist 
ls 2>&1 > dirlist  # will only direct standard output to dirlist (useful option for programmers )
date | tee file1 file2
uptime | tee -a file2
exec &> >(tee -a "$log_file")
exec &> >(tee -a "$log_file")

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

### Bash map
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
### Text processing
```
Contents=$(cat file.txt)

# prints last 10 lines of file.txt
tail -n 10 file.txt

# prints first 10 lines of file.txt
head -n 10 file.txt

# sort file.txt's lines
sort file.txt

# report or omit repeated lines, with -d it reports them
uniq -d file.txt

# prints only the first column before the ',' character
cut -d ',' -f 1 file.txt

# replaces every occurrence of 'okay' with 'great' in file.txt
# (regex compatible)
sed -i 's/okay/great/g' file.txt

# print to stdout all lines of file.txt which match some regex
# The example prints lines which begin with "foo" and end in "bar"
grep "^foo.*bar$" file.txt

# pass the option "-c" to instead print the number of lines matching the regex
grep -c "^foo.*bar$" file.txt

# Other useful options are:
grep -r "^foo.*bar$" someDir/ # recursively `grep`
grep -n "^foo.*bar$" file.txt # give line numbers
grep -rI "^foo.*bar$" someDir/ # recursively `grep`, but ignore binary files

# perform the same initial search, but filter out the lines containing "baz"
grep "^foo.*bar$" file.txt | grep -v "baz"

# if you literally want to search for the string,
# and not the regex, use fgrep (or grep -F)
fgrep "foobar" file.txt

```
### Date
```

date +%D # 04/02/17

date +%Y-%m-%d # 2017-04-02

date +%Y-%m-%d': '%A # 2017-04-02: Sunday

dt=$(/bin/date +"%Y%m%d" -d "2 day ago")

date +%Y:%m:%d -d "yesterday"

 $(date +%Y:%m:%d -d "10 days ago") or $(date +%Y:%m:%d -d "10 day ago")
 
 date --date='-1 day'
 
 YESTERDAY=`TZ=GMT+24 date +%d-%m-%Y`;
 echo $YESTERDAY;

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
* https://www.gnu.org/savannah-checkouts/gnu/bash/manual/bash.html#Shell-Parameter-Expansion
Parameter Expansion gets a value from a variable. It "expands" or prints the value. During the expansion time the value or parameter can be modified.

Syntax | Description
-- | --
${parameter:-word} | Use Default Value.  If 'parameter' is unset or null, 'word' (which may be an expansion) is substituted.  Otherwise, the value of 'parameter' is substituted.
${parameter:=word} | Assign Default Value.  If 'parameter' is unset or null, 'word' (which may be an expansion) is assigned to 'parameter'.  The value  of 'parameter' is then substituted.
${parameter:+word} | Use Alternate Value.  If 'parameter' is null or unset, nothing is substituted, otherwise 'word' (which may be an expansion) is substituted.
${parameter:offset:length} | Substring Expansion.   Expands to up to 'length' characters of 'parameter' starting at the character specified by 'offset' (0-indexed). If ':length' is omitted, go all the way to the end.  If 'offset' is negative (use parentheses!), count backward from the end of 'parameter' instead of forward from the beginning. If 'parameter' is @ or an indexed array name subscripted by @ or *, the result is 'length' positional parameters or members of the array, respectively, starting from 'offset'.
${#parameter} | The length in characters of the value of 'parameter' is substituted. If 'parameter' is an array name subscripted by @ or *, return the number of elements.
${parameter#pattern} | The 'pattern' is matched against the beginning of 'parameter'. The result is the expanded value of 'parameter' with the shortest match deleted.  If 'parameter' is an array name subscripted by @ or *, this will be done on each element. Same for all following items.
${parameter##pattern} | As above, but the longest match is deleted.
${parameter%pattern} | The 'pattern' is matched against the end of 'parameter'. The result is the expanded value of 'parameter' with the shortest match deleted.
${parameter%%pattern} | As above, but the longest match is deleted.
${parameter/pat/string} | Results in the expanded value of 'parameter' with the first (unanchored) match of 'pat' replaced by 'string'. Assume null string when the '/string' part is absent.
${parameter//pat/string} | As above, but every match of 'pat' is replaced.
${parameter/#pat/string} | As above, but matched against the beginning. Useful for adding a common prefix with a null pattern: "${array[@]/#/prefix}".
${parameter/%pat/string} | As above, but matched against the end. Useful for adding a common suffix with a null pattern.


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
```
# Remove $postfix from $name
name="${name%$postfix}"
#Remove suffix
string=${string%$suffix}; 
```

```
filename=$(basename -- "$fullfile")
extension="${filename##*.}"
filename="${filename%.*}"\

% FILE="example.tar.gz"

~% echo "${FILE%%.*}"
example

~% echo "${FILE%.*}"
example.tar

~% echo "${FILE#*.}"
tar.gz

~% echo "${FILE##*.}"
gz


```
```
$ file="$HOME/.secrets/007"; \
echo "File location: $file"; \
echo "Filename: ${file##*/}"; \
echo "Directory of file: ${file%/*}"; \
echo "Non-secret file: ${file/secrets/not_secret}"; \
echo; \
echo "Other file location: ${other:-There is no other file}"; \
echo "Using file if there is no other file: ${other:=$file}"; \
echo "Other filename: ${other##*/}"; \
echo "Other file location length: ${#other}"
File location: /home/lhunath/.secrets/007
Filename: 007
Directory of file: /home/lhunath/.secrets
Non-secret file: /home/lhunath/.not_secret/007

Other file location: There is no other file
Using file if there is no other file: /home/lhunath/.secrets/007
Other filename: 007
Other file location length: 26
```
Remember the difference between ``${v#p}`` and ``${v##p}``. The doubling of the # character means patterns will become greedy. The same goes for ``%``:
```
$ version=1.5.9; echo "MAJOR: ${version%%.*}, MINOR: ${version#*.}."
MAJOR: 1, MINOR: 5.9.
$ echo "Dash: ${version/./-}, Dashes: ${version//./-}."
Dash: 1-5.9, Dashes: 1-5-9.
```
Note: You cannot use multiple PEs together. If you need to execute multiple PEs on a parameter, you will need to use multiple statements:
```
$ file=$HOME/image.jpg; file=${file##*/}; echo "${file%.*}"
image
```
Good Practice:

You may be tempted to use external applications such as sed, awk, cut, perl or others to modify your strings. Be aware that all of these require an extra process to be started, which in some cases can cause slowdowns. Parameter Expansions are the perfect alternative. 

###  Brace Expansion { }
Used to generate arbitrary strings
```
echo {1..10} # => 1 2 3 4 5 6 7 8 9 10
echo {a..z} # => a b c d e f g h i j k l m n o p q r s t u v w x y z
# This will output the range from the start value to the end value
```
### Condition
```
# succeed with the cd or bail with a message
cd $DIR || { echo "cd to $DIR failed." ;  exit ; }
# the && and || operators are of equal precedence and are left Associated
[ -n "$DIR" ] && [ -d "$DIR" ] && cd "$DIR" || exit 2
```
### IF structure
``[`` is a Bash builtin, while ``[[`` is a Bash keyword



```
if [ $Name != $USER ]
then
    echo "Your name isn't your username"
else
    echo "Your name is your username"
fi
# True if the value of $Name is not equal to the current user's login username

# NOTE: if $Name is empty, bash sees the above condition as:
if [ != $USER ]
# which is invalid syntax
# so the "safe" way to use potentially empty variables in bash is:
if [ "$Name" != $USER ] ...
# which, when $Name is empty, is seen by bash as:
if [ "" != $USER ] ...
# which works as expected

# There is also conditional execution
echo "Always executed" || echo "Only executed if first command fails"
# => Always executed
echo "Always executed" && echo "Only executed if first command does NOT fail"
# => Always executed
# => Only executed if first command does NOT fail


# To use && and || with if statements, you need multiple pairs of square brackets:
if [ "$Name" == "Steve" ] && [ "$Age" -eq 15 ]
then
    echo "This will run if $Name is Steve AND $Age is 15."
fi

if [ "$Name" == "Daniya" ] || [ "$Name" == "Zach" ]
then
    echo "This will run if $Name is Daniya OR Zach."
fi

# There is also the `=~` operator, which tests a string against a Regex pattern:
Email=me@example.com
if [[ "$Email" =~ [a-z]+@[a-z]{2,}\.(com|net|org) ]]
then
    echo "Valid email!"
fi
# Note that =~ only works within double [[ ]] square brackets,
# which are subtly different from single [ ].
# See http://www.gnu.org/software/bash/manual/bashref.html#Conditional-Constructs for more on this.
```
```
# Numeric Conditions
[[ NUM -eq NUM ]] Equal
[[ NUM -ne NUM ]] Not equal
[[ NUM -lt NUM ]] Less than
[[ NUM -le NUM ]] Less than or equal to
[[ NUM -gt NUM ]] [[ NUM -ge NUM ]] Greater than or equal to
```

```
# String Conditions
[[ STRING == STRING ]] # Equal
[[ STRING != STRING ]] # Not Equal
[[ -z STRING ]]        # Empty string
[[ -n STRING ]]        # Not empty string
[[ STRING =~ STRING ]] # Regular expression match
```
```
#File Conditions
[[ -f FILE ]] # Is a file
[[ -d FILE ]] # Is a directory
[[ -e FILE ]] # Exists
[[ -r -w -x FILE ]] # Is readable, Writable, executable
[[ -h FILE ]] # Is symbolic link
```
```
#File Conditions Example
if [ ! -f ./pdfgen/pdfgen ]; then
    echo "Building pdfgen binary"
    npm run --prefix pdfgen build:linux
else
    echo "Pdfgen binary already exists, skipping build"
fi


if [ ! -L /usr/local/bin/heroku ];
then
    wget https://cli-assets.heroku.com/branches/stable/heroku-linux-amd64.tar.gz
    sudo mkdir -p /usr/local/lib /usr/local/bin
    sudo tar -xvzf heroku-linux-amd64.tar.gz -C /usr/local/lib
    sudo ln -s /usr/local/lib/heroku/bin/heroku /usr/local/bin/heroku
fi
```
```
# Boolean conditions:
a|[[ ! EXPR ]] |Not
a|[[ BOOL && BOOL ]] |And
a|[[ BOOL || BOOL ]] |OR
```

the double bracket syntax supports an additional comparison operator, =~, which allows the use of regular expressions.
```
if [[ $FN =~ .*xyzz*.*jpg ]]; then ...
```

#### Check if an environment variable is set in bash
```
# long
if [[ -z "${CIRCLE_BRANCH}" ]]; then
    npm run redis-cli flushall
fi
 
npm run sync

# one-liner
[-z "${CIRCLE_BRANCH}"] && npm run redis-cli flushall; npm run sync
```



### Aliases
```
alias ping='ping -c 5' # Redefine command `ping` as alias to send only 5 packets

\ping 192.168.1.1  # Escape the alias and use command with this name instead

alias -p # Print all aliases
```
### WHILE loop
```
while [ true ]
do
    echo "loop body here..."
    break
done
```



### TRAP
The **trap** command allows you to execute a command whenever your script receives a signal.
```
trap "rm $TEMP_FILE; exit" SIGHUP SIGINT SIGTERM # execute `rm` if it receives any of the 
# three listed signals.
``` 

## Aritmetics
```
$ a=5; a+=2; echo "$a"; unset a
52
$ a=5; let a+=2; echo "$a"; unset a
7
$ declare -i a=5; a+=2; echo "$a"; unset a
7
$ a=5+2; echo "$a"; unset a
5+2
$ declare -i a=5+2; echo "$a"; unset a
7
```
Most experienced shell scripters prefer to use explicit arithmetic commands (with ((...)) or let) when they want to perform arithmetic. And they don't use declare -i. The same is explicit declaration of an array using declare -a. It is sufficient to write array=(...) insteed.
The exception to this is the associative array, which must be declared explicitly: ``declare -A myarray``. 
```
declare -i MYVAR #declare variable as integer
declare -i SEE
X=9
Y=3
SEE=X+Y            # only this one will be arithmetic
SAW=X+Y            # this is just a literal string
SUM=$X+$Y          # this is string concatenation
echo "SEE = $SEE"
echo "SAW = $SAW"
echo "SUM = $SUM"
```
```
step=$(( step + 1 )) # $((step++)) will return a numeric value — Which the shell will then take as the name of a command to be executed. If step++ evaluated to 3 then the shell would look for a command named 3.
median_loc=$(( len / 2 ))
dist=$(( dist * 4 ))
if (( OTHERVAL * 10 <= VAL / 5 )) ; then ...
```
### EXPR
Basic arithmetic using expr
```
expr 5 + 4
expr "5 + 4"
expr 5+4
expr 5 \* $1
expr 11 % 2
a=$( expr 10 - 3 )
echo $a # 7
```

### BC
```
echo "12+5" | bc
echo "10^2" | bc
x=`echo "12+5" | bc`
echo $x
#Output:17

pi=`echo "h=10;4*a(1)" | bc -l`
echo $pi

echo "e(3)" | bc -l #exponential^value as output
echo "ibase=2;1111" | bc -l # Convert Decimal to Octal
echo "ibase=2;1111" | bc -l # Convert Binary to Decimal
echo "ibase=2;obase=8;10" | bc -l # Convert Binary to Octal
```

### MAN HELP INFO
```
# Read Bash shell built-ins documentation with the bash `help` built-in:
help
help help
help for
help return
help source
help .

# Read Bash manpage documentation with `man`
apropos bash
man 1 bash
man bash

# Read info documentation with `info` (`?` for help)
apropos info | grep '^info.*('
man info
info info
info 5 info

# Read bash info documentation:
info bash
info bash 'Bash Features'
info bash 6
info --apropos bash
```
Create directory structure 
```
mkdir -p modules/gcs-static-website-bucket
```

#### Repeat command using !
```
​​history
!<number associated with the command>
​​!1​  # rerun first command in history
​​!!​  # rerun the most recent command
```
This comes in handy if you execute a command that should have been run with ``sudo``:
```
​$ ​​mkdir​​ ​​/var/website​
mkdir: /var/website: Permission denied
​$ ​​sudo​​ ​​!!​
```
#### Switching Between Directories
* ``pushd`` - changes your current working directory and adds it to a directory stack, or a list of directories. 
* ``popd`` - removes the first entry from the stack, and then changes your location to the new first entry:

```
$ ​​dirs​​ ​​-v​

0  /usr/bin
1  /tmp
2  /var
3  ~

pushd​​ ​​+2 #  Jump to the /var folder and moves the /var folder to the top of the stack.
cd​​ ​​~3    #  switch to an entry in the stack, but this does modify the stack
```
