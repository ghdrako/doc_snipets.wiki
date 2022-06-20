### Interactive Shells and Non-Interactive Shells
Bash provides the option of two modes in an interactive shell, i.e., login and non-login.
When we log in to a system using [ssh](https://www.baeldung.com/linux/secure-shell-ssh), we get an interactive login shell. This shell reads startup files when invoked.

However, when we invoke a new shell on an already logged-in shell, we get an interactive, non-login shell. This type of shell executes only the ```.bashrc file```.

When a shell doesn’t need any human intervention to execute commands, we call it a non-interactive shell.  For example, **when a script forks a child shell for the execution of commands, the child shell is a non-interactive shell. This shell doesn’t execute any startup file**. It inherits environment variables from the shell that created it.