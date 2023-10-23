#### Escape Sequence
```
# Supported escape sequences:
~.  - terminate connection (and any multiplexed sessions)
~B  - send a BREAK to the remote system
~C  - open a command line
~R  - Request rekey (SSH protocol 2 only)
~^Z - suspend ssh
~#  - list forwarded connections
~&  - background ssh (when waiting for connections to terminate)
~?  - this message
~~  - send the escape character by typing it twice
```
Compare a remote file with a local file
```
ssh user@host cat /path/to/remotefile | diff /path/to/localfile -
```
SSH connection through host in the middle
```
ssh -t reachable_host ssh unreachable_host
```
Run command over SSH on remote host
```
cat > cmd.txt << __EOF__
cat /etc/hosts
__EOF__

ssh host -l user $(<cmd.txt)
```
Get public key from private key
```
ssh-keygen -y -f ~/.ssh/id_rsa
```
Get all fingerprints
```
ssh-keygen -l -f .ssh/known_hosts
```
SSH authentication with user password
```
ssh -o PreferredAuthentications=password -o PubkeyAuthentication=no user@remote_host
```
SSH authentication with publickey
```
ssh -o PreferredAuthentications=publickey -o PubkeyAuthentication=yes -i id_rsa user@remote_host
```
Simple recording SSH session
```
function _ssh_sesslog() {

  _sesdir="<path/to/session/logs>"

  mkdir -p "${_sesdir}" && \
  ssh $@ 2>&1 | tee -a "${_sesdir}/$(date +%Y%m%d).log"

}

# Alias:
alias ssh='_ssh_sesslog'
```
Using Keychain for SSH logins
```
### Delete all of ssh-agent's keys.
function _scl() {

  /usr/bin/keychain --clear

}

### Add key to keychain.
function _scg() {

  /usr/bin/keychain /path/to/private-key
  source "$HOME/.keychain/$HOSTNAME-sh"

}
```
SSH login without processing any login scripts
```
ssh -tt user@host bash

SSH local port forwarding
```
Example 1:
```
# Forwarding our local 2250 port to nmap.org:443 from localhost through localhost
host1> ssh -L 2250:nmap.org:443 localhost

# Connect to the service:
host1> curl -Iks --location -X GET https://localhost:2250
```
Example 2:
```
# Forwarding our local 9051 port to db.d.x:5432 from localhost through node.d.y
host1> ssh -nNT -L 9051:db.d.x:5432 node.d.y

# Connect to the service:
host1> psql -U db_user -d db_dev -p 9051 -h localhost

    -n - redirects stdin from /dev/null
    -N - do not execute a remote command
    -T - disable pseudo-terminal allocation
```
SSH remote port forwarding
```
# Forwarding our local 9051 port to db.d.x:5432 from host2 through node.d.y
host1> ssh -nNT -R 9051:db.d.x:5432 node.d.y

# Connect to the service:
host2> psql -U postgres -d postgres -p 8000 -h localhost
```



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

# copy pubkey to cliboard (linux)
cat ~/.ssh/id_rsa.pub | pbcopy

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

### SCP 
SCP, or the secure copy protocol, was designed as a replacement for RCP.
SFTP, or Secure FTP, is a protocol to replace FTP. It's an interactive protocol,
allowing you to browse remote file systems. OpenSSH includes the client programs
sftp and scp.

```
$ scp source-hostname:filename destination-hostname:filename
$ scp data.txt sloth:stuff.txt
scp -rp /home/mwlucas sloth.blackhelicopters.org:    # recursively copy a directory to another machine, use the arguments -rp
```

#### SFTP
The SSH File Transfer Protocol (SFTP) is more flexible than SCP. Where SCP
only copies files, SFTP permits many different file operations such as renaming
and removing files, listing directories, and so on. SFTP commands are almost
identical to FTP commands to simplify transition. 

