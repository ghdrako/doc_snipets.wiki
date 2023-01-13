```
$ ssh 10.0.0.50 df -h  #  execute a single command on the remote host using ssh
```
####  pubkey auth
```
ssh-keygen
chmod 700 ~/.ssh
chmod 600 ~/.ssh/*
# copy pub key to server
ssh-copy-id user@012.345.67.89
```

naive approach to copy files from internal nodes through a jump server
```
$ ssh -A bob@jump-server
$ ssh bob@internal-server '/usr/local/bin/myscript.sh > output.csv'
$ scp bob@internal-server:output.csv . && exit
$ scp bob@jump-server:output.csv .
```

To forward ports locally, an SSH tunneling could be created to access services in a local machine.
```
$ ssh -N bob@jump-server -L 8080:internal-web-server:3000
```


