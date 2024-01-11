Show release
```
lsb_release -a
```


Clean cache
```
sudo apt clean
```

```
sudo apt update
```

```
deb [trusted=yes] https://myrepo/artifactory/ubuntu-virtual  stretch Release
```

```
sudo apt install ca-certificates
```
But I could not update `ca-certificates` because they were believed current -- and I could not make apt understand they weren't current because, you know, the update was not working.

So:

* Temporarily disable certificate verification by adding
```
    Acquire { https::Verify-Peer false }
```
```
touch /etc/apt/apt.conf.d/99verify-peer.conf \
&& echo >>/etc/apt/apt.conf.d/99verify-peer.conf "Acquire { https::Verify-Peer false }"
```

    in `/etc/apt/apt.conf.d/99verify-peer.conf`.

* Run `apt update` to get the new ca-certificates info
* Run `apt install ca-certificates`
* Re-enable certificate verification
* Edit the file above and remove the peer-verification bypass. If the file is now empty, you may delete it.

