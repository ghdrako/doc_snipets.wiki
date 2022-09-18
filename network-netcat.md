Netcat

Listen
```
nc –l 5500
```
Listen keep open
```
nc -lk 6379
```
Connect
```
nc -zv 192.168.1.15 22
```
Python server
```
python -m SimpleHTTPServer 1337
```
```
 # Connect
    nc -zv <ip> <port>

    # Listen
    nc -l -p <port>       # Listen on port
    nc -w3 <ip> <port>  # Listen for connection from IP on port

    # Search banners
    echo | nc -v -n -w1 <ip> <port min>-<port max>

    # Port scan
    nc –v –n –z –w1 <ip> <port>
```