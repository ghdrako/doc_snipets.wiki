---
tags:
  - bash
  - scripting
  - shell
---

# Bash enviroment bashrc profile

* /etc/profile 
* ~/.bash_profile 
* ~/.bash_login 
* ~/.profile

The /etc/profile file is maintained by your system administrator, and you need root privileges to modify it. This file sets systemwide variables common to all users logging on to the system. Here is a snippet of some typical entries in the /etc/profile file:
```
# No core files by default 
ulimit -S -c 0 > /dev/null 2>&1 
# Set OS variables 
USER="`id -un`" 
LOGNAME=$USER 
MAIL="/var/spool/mail/$USER" 
HOSTNAME=`/bin/hostname` 
HISTSIZE=1000
```
After running the /etc/profile file, the Bash shell next searches for the following files and runs only the first file it locates (in the following order): ~/.bash_profile, ~/.bash_login, ~/.profile.
Here are some typical entries in the oracle user’s ~/.bash_profile file:
```
# User specific environment and startup programs 
export ORACLE_SID=O1212 
export ORACLE_HOME=/u01/app/oracle/product/12.1.0.2/db_1 
export PATH=$PATH:$ORACLE_HOME/bin 
PS1='[\h:\u:${ORACLE_SID}]$ ' 
```
You should be aware of two additional important startup type files:
* ~/.bashrc 
* ~/.bash_logout

If you start a nonlogin Bash shell by typing bash at the command line, the ~/.bashrc file is automatically executed for you. DBAs place commands in ~/.bashrc to ensure that database–related OS commands are consistently set, regardless of whether they are using a login shell or a nonlogin shell. A common technique to address this is to place the following code in the ~/.bash_profile file:
```
# Run .bashrc if it exists 
if [ -f ~/.bashrc ]; then  
. ~/.bashrc 
fi 
```
When first logging on to a server, the previous bit of code checks to see whether the ~/.bashrc file exists; if so, it runs it. This method ensures that aliases and functions are defined in a consistent manner, regardless of whether it is a login or nonlogin shell.
The `~/.bash_logout` file is appropriately named and is executed when you issue the exit command. 
Typically, you might see the clear command executed in the ~/.bash_logout file to clear text off the terminal when logging out.


### Interactive Shells and Non-Interactive Shells
Bash provides the option of two modes in an interactive shell, i.e., login and non-login.
When we log in to a system using [ssh](https://www.baeldung.com/linux/secure-shell-ssh), we get an interactive login shell. This shell reads startup files when invoked.

However, when we invoke a new shell on an already logged-in shell, we get an interactive, non-login shell. This type of shell executes only the ```.bashrc file```.

When a shell doesn’t need any human intervention to execute commands, we call it a non-interactive shell.  For example, **when a script forks a child shell for the execution of commands, the child shell is a non-interactive shell. This shell doesn’t execute any startup file**. It inherits environment variables from the shell that created it.

 Any shell that does not have its stdin, stdout, and stderr attached to a terminal is generally called a non-interactive shell. The most common example of 
non-interactive shells you’ve seen so far are shells that run shell scripts.

### Bash Startup Files
Startup files contain commands that are to be executed on shell startup. This happens even before displaying the command prompt.

#### .bash_profile
The ```.bash_profile``` file contains commands for setting environment variables. Consequently, future shells inherit these variables.

In an interactive login shell, Bash first looks for the ```/etc/profile``` file. If found, Bash reads and executes it in the current shell. As a result, ```/etc/profile``` sets up the environment configuration for all users.

Similarly, Bash then checks if ```.bash_profile``` exists in the home directory. If it does, then Bash executes ```.bash_profile``` in the current shell. Bash then stops looking for other files such as ```.bash_login``` and ```.profile.```

If Bash doesn’t find ```.bash_profile```, then it looks for ```.bash_login``` and ```.profile```, in that order, and executes the first readable file only.

#### .bashrc

bashrc contains commands that are specific to the Bash shells. Every_ interactive non-login shell_ reads `.bashrc` first. Normally ```.bashrc``` is the best place to add aliases and Bash related functions.

An _interactive shell_ is any shell that has its input, output, and error standard streams (stdin, stdout, and stderr, respectively) connected to a terminal, which really just means that an interactive shell is one you interact with through a keyboard and monitor.

 When an interactive shell starts, one of the operations it performs is to run all of the commands in the file `~/.bashrc`.

 The rc in the filename stands for “run commands” (some people also refer to it as “run configuration”). 

```
 # If not running interactively, don′t do anything.
 case $- in
    *i*) ;;
      *) return;;
 esac
 # Don′t put duplicate lines or lines starting with space in the history.
 # See bash(1) for more options.
 HISTCONTROL=ignoreboth
 # Append to the history file; don′t overwrite it.
 shopt -s histappend
 # For setting history length, see HISTSIZE and HISTFILESIZE in bash(1).
 HISTSIZE=1000
 HISTFILESIZE=2000
 ...
 # some more ls aliases
 alias ll=′ls -alF′
 alias la=′ls -A′
 alias l=′ls -CF′
 ...
```
The first part of the file checks to see if the shell is running interactively. Only interactive shells should be customized, so if the shell isn’t running interactively, then return (“exit function or sourced script”) is called to stop processing the configuration file. Since this file is sourced by the shell—that is, executed by the current shell’s environment—you must use return to stop processing it. If you use exit instead, the shell will close as soon as it reads this file on startup, which is definitely not what you want. 





#### .profile

During an interactive shell login, if .bash_profile is not present in the home directory, Bash looks for .bash_login. If found, Bash executes it. If .bash_login is not present in the home directory, Bash looks for .profile and executes it.

.profile can hold the same configurations as .bash_profile or .bash_login. It controls prompt appearance, keyboard sound, shells to open, and individual profile settings that override the variables set in the /etc/profile file.







Generally, **environment variables** are put into ```.bash_profile```. Since the interactive login shell is the first shell, all the default settings required for the environment setup are put in ```.bash_profile```

**Aliases** and **functions** are put into ```.bashrc``` to ensure that these are loaded every time a shell is launched from within the existing environment.

**To avoid login and non-login interactive shell setup difference, .bash_profile calls .bashrc.**
```
.bash_profile:
if [ -f ~/.bashrc ];
then 
    .  ~/.bashrc; 
fi 
PATH=$PATH:$HOME/bin export PATH
```