* https://github.com/secdev/scapy/blob/master/doc/notebooks/Scapy%20in%2015%20minutes.ipynb
* https://scapy.readthedocs.io/en/latest/

Scapy
```
sudo ./run_scap
```

### Create Frames in Scapy

The '/' operator is used to bind layers together.
```
packet = IP()/TCP()
Ether()/packet
```
Protocol fields can be listed using the ``ls()`` function:
```
>>> ls(IP, verbose=True)
```

Scapy packets are objects with some useful methods, such as summary().
```
p = Ether()/IP(dst="www.secdev.org")/TCP()
p.summary()
```


```
#!/usr/bin/python3
import scapy.all as scapy
scapy.send(scapy.IP(dst=”172.16.8.83″) / scapy.ICMP(seq=1234))
```
