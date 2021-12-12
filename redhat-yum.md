### Register to satelite in developer-free subsription:
```
rm -rf /etc/sysconfig/rhn/systemid;yum clean all;subscription-manager clean;rm -rf /var/cache/yum/*;rm -rf /etc/yum.repos.d/*;yum -y localinstall http://s65capsule-mc.pkobp.pl/pub/katello-ca-consumer-latest.noarch.rpm; subscription-manager register --org="mc" --activationkey="actkey_gcp_rhel8_dev_free"
```

### Checking For Updates
```
yum check-update
```

### Updating a Single Package
``` 
yum update package_name
```
### Updating All Packages and Their Dependencies
```
yum update
```
### Updating Packages Automatically 
To customize yum-cron, edit the /etc/sysconfig/yum-cron file
```
yum install yum-cron
chkconfig yum-cron on
service yum-cron start
service yum-cron status
```
Searching Packages
```
yum search term…
```
### Listing Packages
```
yum list glob_expression
yum list abrt-addon\* abrt-plugin\*
yum list all
yum list installed
yum list installed "krb?-*"
yum list available
yum list available gstreamer\*plugin\*
yum grouplist
yum repolist
```