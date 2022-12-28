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