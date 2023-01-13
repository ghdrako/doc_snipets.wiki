* https://www.howtogeek.com/513003/how-to-use-netstat-on-linux/

The functionality of netstat has been replicated over time in different Linux utilities, such as [ip](https://man7.org/linux/man-pages/man8/ip.8.html) and [ss](https://man7.org/linux/man-pages/man8/ss.8.html).

Listing All Sockets
```
netstat -a | less
```
```
$ netstat -i # list the network interfaces on your system
$ netstat -r # display the routing table.
```
An asterisk in the last two lines indicates that no gateway is required to send packets to any host on these networks. This host is directly connected to the networks
```
$ netstat # displays a list of open sockets.
$ netstat -l # show only listening sockets, which by default, are not shown
$ netstat -a # show listening and non-listening sockets. 

$ netstat -help

$ netstat -natu | grep 'ESTABLISHED' # display all established connections from the server
$ netstat -natu | grep 'ESTABLISHED' | grep 61.177.142.158

$ netstat -an | grep 'LISTEN'  # listen on a particular IP:Port

$ netstat -anlp |grep 3937 # show Port Number used by PID

$ netstat -s # overall stats all protocols where you can pay attention to packets discarded messages.

$ netstat -anlp |grep 80 | grep LISTEN  # which PID use/block particular port number
```
-c continous show
```
netstat -anlpc |grep 8080
```