#### Install
Distribution | Command
-- | --
Debian | apt-get install net-tools
Ubuntu | apt-get install net-tools
Alpine | apk add net-tools
Kali Linux | apt-get install net-tools
CentOS | yum install net-tools
Raspbian | apt-get install net-tools
Docker | docker run cmd.cat/arp arp

1. Show current arp table:
```
$ arp -a
```
2. Clear the entire cache:
```
$ arp -a -d
```
3. Delete a specific entry:
```
$ arp -d address
```
4. Create an entry:
```
$ arp -s address mac_address
```

