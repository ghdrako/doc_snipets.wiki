### Install on Ubuntu wsl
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
ansible --version
```

### Inventory 
hosts
```
[all:vars]

ansible_user=dev

[server1]

192.168.0.1

[server2]

192.168.0.2
```
```
ansible -m ping -i hosts all
ansible -m copy -a ‘src=hello.txt dest=/home/dev’ -i hosts all
```
