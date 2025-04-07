### ps
```
ps      # show curent user current session process
ps aux  # show all proces for all users
```

### top
k - kill process


### df
```
df -h
```

### du
```
du -sh /mnt/Storage    # ile zajmuje caly folder
du -sh /mnt/Storage/*  # ile zajmuja podfoldery tego folderu
sudo du -sh /mnt/Storage/*
```

### free
```
free -h
```
total = used + free + buff/cache

W swap used powinno byc 0 inaczej trzeba dolozyc ram

### sysstat - service that regulary collected data
```
yum install sysstat
sudo systemctl enable sysstat
sudo systemctl start sysstat
``` 