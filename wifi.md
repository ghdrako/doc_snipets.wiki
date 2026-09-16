---
tags:
  - wifi
---

# Wifi

* https://systemweakness.com/check-if-your-wireless-adapter-supports-monitor-mode-packet-injection-e3c6b2938beb
#### Monitor mode
Monitor mode enables a wireless network card to passively capture packets without associating with an access point. Think of it like listening to people’s conversations while you walk down the street.

#### Packet injection
Packet injection allows you to craft and inject or send data to wireless devices and networks nearby. Packet injection is commonly used in man-in-the-middle attacks and denial-of-service attacks.

* https://community.intel.com/t5/Wireless/Does-the-AX200-Wi-Fi6-adapter-has-the-support-for-monitor-mode/td-p/724671
what features are supported on windows
```
netsh wlan show wirelesscapabilities
```

Drivers for linux
* https://wireless.wiki.kernel.org/en/users/drivers/iwlwifi

* https://www.intel.pl/content/www/pl/pl/support/articles/000005585/wireless/legacy-intel-wireless-products.html


#### Put Your Card in Monitor Mode
```
$ ifconfig # get interface name
$ airmon-ng start wlan0 # set monitor mode 
$ iwconfig  # verify “Mode:Monitor”
$ aireplay-ng --test wlan0mon # test wlan0mon to start the packet injection test
```
