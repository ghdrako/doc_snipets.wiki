### Install on Ubuntu distro - wsl2
```
sudo apt-add-repository ppa:ansible/ansible
sudo apt-get update
# sudo apt-get install ansible
sudo apt install python3-pip
sudo pip3 install pywinrm
sudo pip3 install pyvmomi
sudo pip3 install ansible
sudo pip3 install ansible[azure]
```

```
$ sudo apt update
$ sudo apt install software-properties-common -y
$ sudo apt-add-repository --yes --update ppa:ansible/ansible
$ sudo apt install ansible -y
$ ansible --version
```
### Inventory 
The default location for inventory is a file called /etc/ansible/hosts. You can specify a different inventory file at the command line using the -i <path> option. 

```
# hosts
[frontends]
testserver ansible_host=192.168.1.13 ansible_port=22 myvar="This is inventory file."
```
### Ansible commandline
```
ansible --version

### Remote execution
ansible all -m ping
ansible -m ping -i hosts all
ansible <hostgroup> -a <command>
ansible all -a "ifconfig -a"

ansible -m copy -a 'src=hello.txt dest=/home/dev' -i hosts all
ansible testserver -i hosts -m ping
ansible testserver -i hosts -m command -a uptime
ansible testserver -i hosts -m command -a tail /var/log/syslog --e ansible_sudo_pass=xxxx
ansible testserver -i hosts -m setup
ansible testserver -i hosts -m setup -a filter=ansible_distribution*
ansible testserver -i hosts -m copy -a src=/etc/apt/sources.list dest=/tmp/sources.list
ansible testserver -i hosts -m file -a dest=/tmp/user1/new mode=777 owner=<owner> group=<group> state=directory
ansible testserver -i hosts -m file -a dest=/tmp/user1/new mode=777 state=absent
ansible testserver -i hosts -m apt -a name=nginx -b --e ansible_sudo_pass=xxxx
ansible testserver -i hosts -m apt -a name=nginx state=present -b --e ansible_sudo_pass=xxxx
ansible testserver -i hosts -m service -a name=nginx state=stop -b --e ansible_sudo_pass=xxxx
ansible testserver -i hosts -m service -a name=nginx state=stoped -b --e ansible_sudo_pass=xxxx
```
### Ansible playbook
```
ansible-playbook <YAML>                   # Run on all hosts defined
ansible-playbook <YAML> -f 10             # Run 10 hosts parallel
ansible-playbook <YAML> --verbose         # Verbose on successful tasks
ansible-playbook <YAML> -C                # Test run
ansible-playbook <YAML> -C -D             # Dry run
ansible-playbook <YAML> -l <host>         # Run on single host
ansible-playbook --syntax-check <YAML>    # Syntax Check
ansible-playbook <YAML> --list-hosts
ansible-playbook <YAML> --list-tasks

ansible-playbook -i hosts vars_playbook.yml -e "myvar='Command line var'"
```
### Debugging

List facts and state of a host
```
ansible <host> -m setup                            # All facts for one host
ansible <host> -m setup -a 'filter=ansible_eth*'   # Only ansible fact for one host
ansible all -m setup -a 'filter=facter_*'          # Only facter facts but for all hosts
```
Save facts to per-host files in /tmp/facts
```
ansible all -m setup --tree /tmp/facts
```