Nadanie uprawnien userowi tomcat do startowania ... service
```
/etc/sudoers.d/tomcat-service
 
tomcat ALL=(root) NOPASSWD: /usr/bin/systemctl start tomcat.service, \
                          /usr/bin/systemctl stop tomcat.service, \
                          /usr/bin/systemctl restart tomcat.service, \
                          /usr/bin/systemctl status tomcat.service

```