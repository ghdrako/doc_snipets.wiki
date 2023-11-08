* ``history``: This is a Bash command that allows you to view
the history list of previously executed commands. Typing
history in the terminal will display a list of commands, along
with their line numbers.
* ``!!``: This shortcut executes the immediately previous com-
mand in the history list. For example, typing !! will execute
the command on the line immediately above the current
command.
* ``!n``: This shortcut executes the command with the line number
n in the history list. For example, typing !3 will execute the
command on line 3 of the history list.
* ``^``: This symbol allows you to replace part of a command from
the history list. For example, typing ^old^new will replace the
first occurrence of old with new in the most recent command.
* ``!$``: This shortcut references the last argument of the previous
command. For example, if the previous command was ls
/home/alice/Desktop, typing rm !$ would delete the file or
directory listed as the last argument (/home/alice/Desktop
in this case).

