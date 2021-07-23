### Status

```
udo ufw status                              # check firewall status 
sudo ufw status verbose                     # detail status
sudo ufw status numbered                    # Display firewall rule numbers
sudo ufw status verbose | grep -i default   # Display default firewall policy
sudo ufw status | grep 22
sudo ufw status | grep -i deny

```

### Delete rule
'''
ufw status numbered
ufw delete 2

ufw delete allow from 192.168.1.10 to any port 22 proto tcp  # prefixing orginal rule with ufw delete command

ufw reset                                                    # remove all firewall rules and also it will disable the UFW on Ubuntu.
```

### allow
```
ufw allow from <Remote-IP> to <local-IP>
ufw allow from 192.168.1.50
ufw allow from 192.168.1.50 to 192.168.0.10
ufw allow from 192.168.1.10 to any proto tcp           #  allow all network traffic related to the TCP protocol to the IP Address 192.168.1.10 from the Ubuntu firewall
ufw allow from 192.168.1.10 to any proto tcp port 80   # Open Port 80 (HTTP Traffic) to the IP Address 192.168.1.10 from Ubuntu Firewall
ufw allow from 192.168.1.0/24 to any proto tcp port 21 # Allow FTP Traffic on 192.168.1.0/24 Netwok.
```

```