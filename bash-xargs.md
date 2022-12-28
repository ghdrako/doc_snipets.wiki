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
