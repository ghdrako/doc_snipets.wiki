---
tags:
  - bash
  - scripting
  - shell
---

# Bash pipeline

In Linux/Solaris, you can instruct a command to receive its input from a file with the < character. This technique is known as _redirection_. In this example, the mailx command is used to send a trace file named to an e-mail address:
```
$ mailx -s "trace file" dba@gmail.com <O1212_ora_21018.trc 
```
You can also use the output of one command as the input to another command. This technique is known as pipelining. The pipe (`|`) character instructs a process to receive its input from the output of another process. This example uses the output of the cat command as the input to the mail command:
```
$ cat O1212_ora_21018.trc | mailx -s "trace file" dba@gmail.com 
```
This technique of piping the output from one command to another is an extremely powerful tool. It is called a pipe because the output of the first command flows through the pipe and becomes the input of the next command. You can also think of the pipe as a temporary memory buffer that holds the output from the
command to the left of the pipe. The command to the right of the pipe uses the output stored in the memory buffer as its input. Youuse this method to chain commands together to perform complex tasks. 
 
In Linux/Solaris, there are three data streams associated with a process:
* Standard input (also called standard in or stdin) 
* Standard output (also called standard out or stdout) 
* Standard error (also called stderr) 

Operation Bash Shell | Redirection Syntax 
---- | ----
Reads standard input from a file | command <file 
Reads standard input until end of marker | command <<end of marker 
Writes standard output to a file | command >file 
Appends standard output to end of file | command >>file 
Writes standard output and standard error to separate files | command >file 2>file2 
Writes standard output and standard error to the same file | command >file 2>&1 
Writes standard output and standard error to the same file | command &> file 
Appends standard output and standard error to the end of a file | command >>file 2>&1 
Sends (pipe) standard output of first command to input of second command | `command | command2` 
Sends (pipe) standard output and standard error to input of second command | `command 2>&1 | command2`

The > and >> redirection operators are used to redirect standard output. Also notice that the redirection operators > and >> are shorthand for 1> and 1>>.
Table 2-4. Command Input and Output Redirection Operators Operation Bash Shell Redirection Syntax Reads standard input from a file command <file Reads standard input until end of marker command <<end of marker Writes standard output to a file command >file Appends standard output to end of file command >>file Writes standard output and standard error to separate files command >file 2>file2 Writes standard output and standard error to the same file command >file 2>&1 Writes standard output and standard error to the same file command &> file Appends standard output and standard error to the end of a file command >>file 2>&1 Sends (pipe) standard output of first command to input of second command command | command2 Sends (pipe) standard output and standard error to input of second command command 2>&1 | command2 The 2> and 2>> redirection operators are used to redirect standard error. The syntax 2>&1 instructs the shell to redirect the standard error stream to the same location as standard output. In the Bash shell, you can also use the syntax &> to send both standard error and standard output to the same file.
The &0, &1, and &2 file descriptors are synonymous with the /dev/stdin, /dev/stdout, and /dev/stderr files, respectively. To illustrate this point, this example uses the file /dev/stdout to redirect standard error to the same location as standard output:
```
$ cat initBRDSTN.ora 1>myfile.txt 2>/dev/stdout The previous command is equivalent to the following:
$ cat initBRDSTN.ora 1>myfile.txt 2>&1 The
```

#### pipefail
The default behavior of the shell is to set the exit status of a pipeline to be the same as the exit status of the last command in the pipeline.
```
size=$(df -Ph /non-exists | awk 'NR == 2{print $3}') \
&& echo Size is ${size}
```
Despite the df command in the subshell failing and so returning 1, awk returns a 0: this makes the whole subshell return 0, causing the parent shell to go on and print an empty size.

This behavior can be altered by setting the pipefail option: when it is set, when dealing with pipelines, the exit status of the pipeline is the exit status of the last command to exit with a non-zero status, or zero if all commands in the pipeline exit successfully
```
set -o pipefail; df -Ph /non-exists | awk 'NR == 2{print $3}'
echo $?
```
This outcome of the echo command is 1 indeed. So, a safer and more robust 
statement is
```
size=$(set -o pipefail; df -Ph /non-exists | awk 'NR == 2{print $3}') 
&& echo Size is ${size}
```

```
$ set -o pipefail
$ seq 1 1000000 | head -1
1
$ echo $?
141
```
kod 141 to pipefail z kernela

https://tldp.org/LDP/lpg/node20.html

6.3.5 The Infamous SIGPIPE Signal
On a last note, pipes must have a reader and a writer. If a process tries to write to a pipe that has no reader, it will be sent the SIGPIPE signal from the kernel. This is imperative when more than two processes are involved in a pipeline.
```
$ set -o pipefail
$ seq 1 10 | head -10
1
$ echo $?
0
```


```
A  pipeline is a sequence of one or more commands separated by one of the control operators | or |&.  The
    format for a pipeline is:

           [time [-p]] [ ! ] command [ [|⎪|&] command2 ... ]

    The standard output of command is connected  via  a  pipe  to  the  standard  input  of  command2.   This
    connection  is performed before any redirections specified by the command (see REDIRECTION below).  If |&
    is used, the standard error of command is connected to command2's standard input through the pipe; it  is
    shorthand  for  2>&1  |.   This  implicit  redirection  of  the  standard  error  is  performed after any
    redirections specified by the command.

    The return status of a pipeline is the exit status of the last command, unless  the  pipefail  option  is
    enabled.   If  pipefail  is  enabled,  the  pipeline's return status is the value of the last (rightmost)
    command to exit with a non-zero status, or zero if all commands exit successfully.  If the reserved  word
    !   precedes  a  pipeline, the exit status of that pipeline is the logical negation of the exit status as
    described above.  The shell waits for all commands in the pipeline to terminate before returning a value.

    If the time reserved word precedes a pipeline, the elapsed as well as user and system  time  consumed  by
    its execution are reported when the pipeline terminates.  The -p option changes the output format to that
    specified by POSIX.  When the shell is in posix mode, it does not recognize time as a  reserved  word  if
    the  next  token begins with a `-'.  The TIMEFORMAT variable may be set to a format string that specifies
    how the timing information should be displayed; see the description of TIMEFORMAT under  Shell  Variables
    below.

    When the shell is in posix mode, time may be followed by a newline.  In this case, the shell displays the
    total user and system time consumed by the shell and its children.  The TIMEFORMAT variable may  be  used
    to specify the format of the time information.

    Each command in a pipeline is executed as a separate process (i.e., in a subshell).
```