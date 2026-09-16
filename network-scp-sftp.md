---
tags:
  - networking
  - sysadmin
---

# Network scp sftp

```
ftp hostname.lub.ip 2121
lftp -u użytkownik,hasło -p 2121 hostname.lub.ip
ftp ftp://USERNAME:PASSWORD@ftp.twoj-serwer.pl/ekstrakty/EST
lftp -u USERNAME,PASSWORD ftp://ftp.twoj-serwer.pl/ekstrakty/EST -e "ls; bye"
lftp -u USERNAME,PASSWORD ftp://ftp.twoj-serwer.pl/ekstrakty/EST
```
scp a.txt 10.0.0.50:/home/me
```
```
sftp 10.0.0.50
```