* https://www.ssh.com/academy/ssh/sshd_config

Install
```
sudo apt install openssh-server
sudo ufw status
sudo ufw enable
sudo ufw allow ssh
sudo ufw reload
```

#### Generate server key
```
sudo sshd -d -p 2222
```
```
sudo mkdir /run/sshd
```

#### Start manual in debug mode
```
sudo sshd -d -p 2222
```
#### Reinstall
```
sudo apt-get -o Dpkg::Options::="--force-confmiss" install --reinstall openssh-client
```
#### sshd config file
```
sudo cat /etc/ssh/sshd_config
```

```
sudo systemctl status sshd
sudo systemctl start sshd
sudo systemctl enable --now ssh
journalctl -xeu ssh.service
sudo systemctl stop sshd
sudo systemctl reload sshd
sudo systemctl restart sshd
```