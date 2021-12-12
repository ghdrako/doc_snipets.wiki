Register to satelite in developer-free subsription:
```
rm -rf /etc/sysconfig/rhn/systemid;yum clean all;subscription-manager clean;rm -rf /var/cache/yum/*;rm -rf /etc/yum.repos.d/*;yum -y localinstall http://s65capsule-mc.pkobp.pl/pub/katello-ca-consumer-latest.noarch.rpm; subscription-manager register --org="mc" --activationkey="actkey_gcp_rhel8_dev_free"
```