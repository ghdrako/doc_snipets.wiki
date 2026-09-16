---
tags:
  - networking
  - sysadmin
---

# Network nat Port forwarding

* https://blog.oddbit.com/post/2023-02-19-vrf-and-nat/



NAT - technika przesyłania [ruchu sieciowego](https://pl.wikipedia.org/wiki/Sie%C4%87_komputerowa) poprzez [router](https://pl.wikipedia.org/wiki/Router), która wiąże się ze zmianą źródłowych lub docelowych [adresów IP](https://pl.wikipedia.org/wiki/Adres_IP)[[1]](https://pl.wikipedia.org/wiki/Network_Address_Translation#cite_note-1), zwykle również numerów portów [TCP](https://pl.wikipedia.org/wiki/Protok%C3%B3%C5%82_sterowania_transmisj%C4%85)/[UDP](https://pl.wikipedia.org/wiki/User_Datagram_Protocol) [pakietów](https://pl.wikipedia.org/wiki/Pakiet_telekomunikacyjny) [IP](https://pl.wikipedia.org/wiki/Protok%C3%B3%C5%82_internetowy) podczas ich przepływu. Zmieniane są także [sumy kontrolne](https://pl.wikipedia.org/wiki/Suma_kontrolna) (zarówno w [pakiecie](https://pl.wikipedia.org/wiki/Pakiet_telekomunikacyjny) IP, jak i w segmencie TCP/UDP), aby potwierdzić wprowadzone zmiany.

Większość systemów korzystających z NAT ma na celu umożliwienie dostępu wielu [hostom](https://pl.wikipedia.org/wiki/Host) w [sieci prywatnej](https://pl.wikipedia.org/wiki/Sie%C4%87_wewn%C4%99trzna) do [Internetu](https://pl.wikipedia.org/wiki/Internet) przy wykorzystaniu pojedynczego publicznego adresu IP (zob. [brama sieciowa](https://pl.wikipedia.org/wiki/Brama_sieciowa)).

Dwa podstawowe typy NAT:
* SNAT (Source Network Address Translation) to technika polegająca na zmianie adresu źródłowego pakietu [IP](https://pl.wikipedia.org/wiki/Protok%C3%B3%C5%82_internetowy) na jakiś inny. Stosowana często w przypadku podłączenia sieci dysponującej adresami prywatnymi do sieci Internet. Wtedy [router](https://pl.wikipedia.org/wiki/Router), przez który podłączono sieć, podmienia adres źródłowy prywatny na adres publiczny (najczęściej swój własny).
* DNAT (Destination Network Address Translation) to technika polegająca na zmianie adresu docelowego pakietu [IP](https://pl.wikipedia.org/wiki/Protok%C3%B3%C5%82_internetowy) na jakiś inny. Stosowana często w przypadku, gdy [serwer](https://pl.wikipedia.org/wiki/Serwer), który ma być dostępny z Internetu ma tylko adres prywatny. W tym przypadku router dokonuje translacji adresu docelowego pakietów IP z Internetu na adres tego serwera.

W przypadku systemu operacyjnego [GNU/Linux](https://pl.wikipedia.org/wiki/GNU/Linux) funkcje NAT definiowane są za pomocą programów [iptables](https://pl.wikipedia.org/wiki/Iptables) lub [ipchains](https://pl.wikipedia.org/wiki/Ipchains).


To set up NAT using iptables, you can use the following basic commands:
```
 echo 1 > /proc/sys/net/ipv4/ip_forward
```
This will enable forwarding, which allows your machine to
forward packets from one interface to another. This particular
command updates the Linux kernel configuration on the fly
by using the proc filesystem. You can achieve the same thing
using the sysctl command:
```
sudo sysctl -w net.ipv4.ip_forward=1
```
To configure NAT for a local network such as
192.168.10.0/24, you will need to run the following
commands as root user:
```
sudo iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
sudo iptables -A FORWARD -i eth0 -o eth1 -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A FORWARD -i eth1 -o eth0 -j ACCEPT
```
Note that eth0 is the interface connected to the internet, and
eth1 is the interface connected to the internal network.
The MASQUERADE target is used to implement NAT on a Linux
router. When packets pass through the router and are sent out
to the internet, the MASQUERADE target changes the source
address of the packets to the router’s public IP address. This
allows devices on the internal network to communicate with
devices on the internet using the router’s public IP address as
a source address, effectively hiding the internal network from
the internet.
The MASQUERADE target is typically used in the POSTROUTING
chain of the nat table and is commonly applied to the
interface that is connected to the internet. It works only with
dynamically assigned IP addresses (DHCP) and it’s mostly
used in the case of a home router.


#### Port forwarding
Port forwarding is a technique that’s used to direct network
traffic from one network address and port to another. This
can be useful for directing incoming traffic to a specific
service or application running on a computer or network
device. This helps with accessing services or applications on a
private network from a remote location, or for making
services or applications running on a private network
accessible to the public.
Essentially, it’s another use of NAT as you will change the
destination IP (and also port) of the packet that arrived on
your machine.
To forward packets coming into TCP port 80 on the eth0
interface to internal IP 192.168.10.101 on port 8080 using
iptables, you can use the following commands:
```
sudo iptables -t nat -A PREROUTING -i eth0 -p tcp --dport 80 -j DNAT --to-destination 192.168.10.101:8080
sudo iptables -t nat -A POSTROUTING -j MASQUERADE
```
We need **MASQUERADE** here as we want to hide the internal IP
from the outside.