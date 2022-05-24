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
ftp
```
curl ftp://user:password@example.com/
curl "ftp://example.com/foo;type=A" # ascii
curl "ftp://example.com/foo;type=I" # binary
curl "ftp://example.com/foo;type=D" # resource is directory
```
ipv6
```
curl http://[2a04:4e42::561]/
curl http://[fdea::1]:8080/
```
url globing -O option
```
curl -O "http://example.com/[1-100].png"
curl -O "http://example.com/[001-100].png"
curl -O "http://example.com/[0-100:2].png"
curl -O "http://example.com/section[a-z].html"  # alfabetical
curl -O "http://example.com/{one,two,three,alpha,beta}.html" # list
curl -O "http://example.com/{Ben,Alice,Frank}-{100x100,1000x1000}.jpg" # combination
curl -O "http://example.com/{web,mail}-log[0-6].txt"
curl "http://{one,two}.example.com" -o "file_#1.txt"  # output reference to glob #[num]
curl "http://{site,host}.host[1-5].example.com" -o "subdir/#1_#2"

```
Config file -K/--config option
```
curl -K cmdline.txt http://example.com
cmdline.txt:

--location
# ask to do HEAD request
--head
user-agent "Everything-is-an-agent"
url = "http://example.com"

```
Default config file
1. ```$CURL_HOME/.curlrc```
2. ```$XDG_CONFIG_HOME/.curlrc```
3. ```$HOME/.curlrc```
4. Windows: ```%USERPROFILE%\\.curlrc```
5. Windows: ```%APPDATA%\\.curlrc```
6. Windows: ```%USERPROFILE%\\Application Data\\.curlrc```
