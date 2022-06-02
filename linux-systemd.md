* https://docs.fedoraproject.org/en-US/quick-docs/understanding-and-administering-systemd/


/etc/systemd/system/ - tu wrzucamy *.service np cloud-sql-proxy.service stunnel.service itd



```/etc/systemd/system/``` directory chock-full of symlinks to files in ```usr/lib/systemd/system/```. ```/usr/lib/systemd/system/``` contains init scripts; to start a service at boot it must be linked to ```/etc/systemd/system/```. The systemctl command does this for you when you enable a new service

* ```/usr/lib/systemd/system/```  Systemd unit files distributed with installed RPM packages.
* ```/run/systemd/system/```      Systemd unit files created at run time. This directory takes precedence over the directory with installed service unit files.
* ```/etc/systemd/system/```      Systemd unit files created by systemctl enable as well as unit files added for extending a service. This directory takes precedence over the directory with runtime unit files.

Command:
* systemctl start name.service
* systemctl stop name.service
* systemctl restart name.service
* systemctl try-restart name.service # Restarts a service only if it is running. 
* systemctl reload name.service      # Reloads configuration.  
* systemctl status name.service
* systemctl is-active name.service
* systemctl is-enabled name.service
* systemctl list-units --type service --all  # Displays the status of all services. 
* systemctl enable name.service
* systemctl disable name.service
* systemctl list-dependencies --after
* systemctl list-dependencies --before
* systemctl list-units --type service  # list all currently loaded service units
* systemctl list-units --type service --all
* systemctl mask name.service           # Prevent a service from starting dynamically or even manually unless unmasked
* systemctl edit httpd.service
* **systemctl daemon-reload**           # To make systemd aware of the new service, reload its service files


```
[Unit]
Description=My custom service
After=network.target

[Service]
Type=simple
ExecStart=/usr/bin/sleep infinity

[Install]
WantedBy=multi-user.target
```