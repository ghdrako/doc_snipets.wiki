## Curl 
* https://curl.se/docs/manual.html
* https://everything.curl.dev/

curl has many different supported protocols. However, curl will use HTTP protocol by default if no protocol is provided. 
````
curl example.com
````
You can call a specific protocol by prefacing the URL with the protocol name. 
````
curl http://example.com
curl ftp://example.com
````
list of curl supported protocols:
DICT
FILE
FTP
FTPS
GOPHER
HTTP
HTTPS
IMAP
IMAPS
LDAP
POP3
RTMP
RTSP
SCP
SFTP
SMB
SMBS
TELNET
TFTP

### Insecure mode
````
curl -k url
curl --insecure url
curl --insecure [options] url
curl --insecure -I url

curl -k  is giving you insecure https connection to the server. 
curl -k https://example.com:8443/cli/agentCLI -u username:password

````
To download the .pem from the server:
    • that is usually found in /etc/ssl/ if you have access to the server, 
    • or that you can download, 
using: 
````
echo "HEAD / HTTP/1.0\n Host: example.com\n\n EOT\n" | 
openssl s_client -prexit -connect example.com:8443 > cert.pem
````
to your computer, keep only the part between BEGIN CERTIFICATE and END CERTIFICATE within the file (including the BEGIN/END lines) and give it as parameter to the --cacert option, you might also download it. Then you'll get to authenticate your server each time you connect!
````
curl --cacert cert.pem https://example.com:8443/cli/agentCLI -u username:password
````
### Verbose mode
````
curl -v url
````

```
curl https://mysite.com --cacert gd_bundle.crt
```
