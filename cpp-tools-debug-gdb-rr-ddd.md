* https://rr-project.org/ - C/C++ debugging tool for Linux
* https://en.wikipedia.org/wiki/Rr_(debugging)
* https://begriffs.com/posts/2022-07-17-debugging-gdb-ddd.html
Debuging proces
* adding trace code, 
* recompiling the program, `$ gcc -g -Wall -o insert_sort ins.c` 
   *  `-g` option to GCC to tell the compiler to save
the symbol table
* running the program and analyzing the output of the trace code, 
* removing the trace code after the bug is ﬁxed,
* repeating these steps for each new bug that is discovered. 

#### gdb
* start in TUI mode
```
$ gdb insert_sort -tui
```
` CTRL-X-A` -  command toggles you in and out of TUI mode and is useful if you wish, for example, to temporarily leave TUI mode so that you can read GDB’s online help more conveniently, or so that you can see more of your GDB command history together on one screen.

* run program
```
(gdb) run 12 5
```

* inspecting variables
```
(gdb) print j
```
*  watchpoint combines the notions of breakpoint and variable inspection. , GDB will pause execution whenever the
value of z changes.
```
(gdb) watch z
```
* ﬁnd the ﬁrst point in the execution of the program at which the value of z exceeds 28
```
(gdb) watch (z > 28)
```
```
(gdb) frame 1
```
### ddd

#### rr
```
$rr record /your/application --args
...
something go wrong
$rr replay   #start gdb session
GNU gdb (GDB)
```

