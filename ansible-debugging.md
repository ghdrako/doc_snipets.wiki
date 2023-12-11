#### Verbose Logging
Functionality
* `-v`: Basic verbosity, provides a high-level overview.
* `-vv`: More detailed, includes information about the invocation.
* `-vvv`: Even more detailed, shows the exact command being executed.
* `-vvvv`: Maximum verbosity, provides complete information, including connection details.
Usage
The verbosity level can be set when running a playbook using the ansible-playbook
command. For example,
```
ansible-playbook -vv playbook.yml
```