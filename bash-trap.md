* https://www.putorius.net/using-trap-to-exit-bash-scripts-cleanly.html
* http://redsymbol.net/articles/bash-exit-traps/


```
trap [options] "[arguments]" [signals]
```
**Arguments** are the commands trap executes upon detecting a signal. Unless the command is only one word, it should be enclosed with quotation marks `" "`. If the argument contains more than one command, separate them with a semicolon `;`.


#### Perform necessary cleanup operations in all situation
pseudo-signal provided by bash, called `EXIT`, that you can [trap](http://www.gnu.org/software/bash/manual/bashref.html#index-trap); commands or functions trapped on it will execute when the script exits for any reason.

```
cleanup() {
  # do the cleanup
}

trap cleanup EXIT
```

Example
```
    #!/bin/bash
    scratch=$(mktemp -d -t tmp.XXXXXXXXXX)
    function finish {
      rm -rf "$scratch"
    }
    trap finish EXIT
```

#### Display a List of Signal Names and Their Numbers
```
trap -l
```

#### Using Traps to Ensure Service Availability

```
#!/bin/bash
# Set trap on EXIT for service
trap "systemctl start smb.service" EXIT

# Stop service
systemctl stop smb.service

# Create the tarball
tar czf windows_share.tar.gz /srv/WindowsTeam/

# There is no need to restart the service in the script, 
# the trap will catch any exit, even successful
```

#### Ensure a Port is Closed After Script Completion
```
#!/bin/bash
trap "iptables -D INPUT -p tcp -s 10.0.0.222 --dport 32400 -j ACCEPT" EXIT
echo "Opening ports for kiddos 2 hours of TV time"
iptables -I INPUT -p tcp -s 10.0.0.222 --dport 32400 -j ACCEPT
sleep 7200
```

#### Ensure a File Cleanup 
```
#!/bin/bash
trap "rm -f /tmp/output.txt" EXIT
yum -y update > /tmp/output.txt
if grep -qi "kernel" /tmp/output.txt; then
     mail -s "KERNEL UPDATED" user@example.com < /tmp/output.txt
fi
```