* [xargs man page](http://man7.org/linux/man-pages/man1/xargs.1.html)
* [xargs vs. exec {}](https://danielmiessler.com/blog/linux-xargs-vs-exec/)
* [find exec vs find xargs](https://www.everythingcli.org/find-exec-vs-find-xargs/)

By default ``xargs`` reads items from standard input as separated by blanks and executes a command once for each argument. 

```
echo 'one two three' | xargs mkdir
ls
one two three
```

When filenames contains spaces you need to use -d option to change delimiter
```
ls 'one two three.txt' 'four.txt' find . -name '*.txt' | xargs -d '\n' rm
```

### use xargs with find
The most common usage of xargs is to use it with the [find](https://shapeshed.com/unix-find/) command. This uses find to search for files or directories and then uses xargs to operate on the results.
```
find /tmp -mtime +14 | xargs rm
```

### xargs v exec

The find command supports the ``-exec`` option that allows arbitrary commands to be performed on found files.
```
find ./foo -type f -name "*.txt" -exec rm {} \; 
find ./foo -type f -name "*.txt" | xargs rm
```

Clearly using xargs is far more efficient. In fact [several](https://danielmiessler.com/blog/linux-xargs-vs-exec/) [benchmarks](https://www.everythingcli.org/find-exec-vs-find-xargs/) suggest using xargs over exec {} is six times more efficient.
### print commands that are executed

The ``-t`` option prints each command that will be executed to the terminal. This can be helpful when debugging scripts.
```
echo 'one two three' | xargs -t rm
rm one two three
```
### view the command and prompt for execution

The ``-p`` command will print the command to be executed and prompt the user to run it. This can be useful for destructive operations where you really want to be sure on the command to be run. l
```
echo 'one two three' | xargs -p touch
touch one two three ?...
```

### run multiple commands with xargs
It is possible to run multiple commands with xargs by using the ``-I`` flag. This replaces occurrences of the argument with the argument passed to xargs. The following echos a string and creates a folder.
```
cat foo.txt
one
two
three

cat foo.txt | xargs -I % sh -c 'echo %; mkdir %'
one 
two
three

ls 
one two three
```