TLS
* https://realpython.com/python-https/
* https://trustme.readthedocs.io/en/latest/
* https://www.geeksforgeeks.org/how-to-install-and-use-ssl-certificate-in-python/

mTLS
* https://smallstep.com/hello-mtls/doc/client/requests
* https://pypi.org/project/mtls/
* https://stackoverflow.com/questions/44343230/mutual-ssl-authentication-in-simple-echo-client-server-python-sockets-ssl-m


```
#script.py
import BaseHTTPServer, SimpleHTTPServer
import ssl
httpd = BaseHTTPServer.HTTPServer(('localhost', 443),
SimpleHTTPServer.SimpleHTTPRequestHandler)
httpd.socket = ssl.wrap_socket (httpd.socket,
keyfile="key.pem",
certfile='cert.pem', server_side=True)
httpd.serve_forever()


```