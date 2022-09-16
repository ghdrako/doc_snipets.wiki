strace is a diagnostic, debugging and instructional userspace utility for Linux.
The strace command allows us to trace the system calls made by a program.
 By default, strace writes its output to stderr, but we can change this using the –o filename option.
 
 strace date 2>&1 | grep open
 ```
 strace -e trace=open,close date -  select the events to be traced. In example we trace open() and close() system calls
 ```
 Options:
 The –p pid option is used to trace an existing process, by specifying its process ID. 
 The –c option causes strace to print a summary of all system calls made by the
               program. For each system call, the summary information includes the total num-
               ber of calls, the number of calls that failed, and the total time spent executing
               the calls.
  The –f option causes children of this process also to be traced. If we are sending
                trace output to a file (–o filename), then the alternative –ff option causes each pro-
                cess to write its trace output to a file named filename.PID.
                
  strace -e	read=3 /bin/ls  - to see all of the data that was being read into file descriptor 3
         -e	write=fd	to	see	written	data
         
  ltrace - library	trace   
  ftrace - Function	trace https://github.com/elfmaster/ftrace