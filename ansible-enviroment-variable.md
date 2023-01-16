Let say we need to retrieve the environment variables from the remote hosts so we can use the ``ansible_env`` inbuilt variable, which retrieves the stored environment variables on the remote operating systems.
```
$ cat envtest1.yml
---
- name: Ansible playbook to retrieve environment variables on windows servers.
hosts: winservers
tasks:
- debug:
msg: "{{ansible_env}}"

$ ansible-playbook envtest1.yml
```

For the Linux OS:
```
$ cat envtest1.yml
---
- name: Ansible playbook to retrieve environment variables on linux servers.
hosts: linuxservers
tasks:
- debug:
msg: "{{ansible_env}}"

$ ansible-playbook envtest1.yml

```

Another way to retrieve the variable using the default ansible module: ``ansible.builtin.env``. We need to get the variable values using the ``lookup`` operation as shown below.
```
$ cat envtest1.yml
---
- name: Ansible playbook to retrieve environment variables on linux servers.
hosts: linuxservers
tasks:
- debug:
msg: "{{ lookup('env','HOME') }}"

$ ansible-playbook envtest1.yml
```