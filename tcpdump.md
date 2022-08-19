#### Filtrowanie po interfejsach
```
# List interface
tcpdump -D  # tcpdump –list-interface
# sniff on all interface
tcpdump -i any
# sniff in single interface
tcpdump -i eth0
```
#### Filtrowanie po adresach
```
tcpdump -i [interface] host [host]
tcpdump -i [interface] net [subnet]
tcpdump -i [interface] src [host]
tcpdump -i [interface] dst [host]

# filter on specific ip addres
tcpdump -i eth0 host 192.168.1.10
# filter on specific subnet (CIDR)
tcpdump -i eth0 net 192.168.1.0/24
# filtrowanie nia podstawie kierunku  src albo dst uzywajac host albo net
tcpdump -i eth0 src host 192.168.1.10
tcpdump 'host ubunlog.com'
```
#### Filtrowanie po portach i protokołach
```
tcpdump -i [interface] port [port number]
tcpdump -i [interface] portrange [port range]

# Filtrowanie po protokołach np.: tcp, udp, icmp, arp itp.
tcpdump -i eth0 icmp
# Filtrowanie po portach (mozna uzyc kierunku src/dst)
tcpdump -i eth0 port 53
tcpdump -i eth0 dst port 443
tcpdump 'tcp portrange 3000-5000'
```
#### Łączenie wielu operatorów w jednym filtrze
```
tcpdump -i eth0 host 192.168.1.1 and host 192.168.1.10 # oba warunki spelnione jednoczesnie - komunikacja miedzy dwoma adresami ip
tcpdump -i eth0 host 192.168.1.10 and port 443         # filtrowanie przez ip i usluge(port)
tcpdump -i eth0 port 80 or port 443                    # operator or
tcpdump -i eth0 net 192.168.1.0/24 and not host 192.168.1.20 # oerator not
tcpdump -i eth0 port 53 and '(udp or tcp)’             # wymuszenie kolejnosci operatorow w filtrze
tcpdump 'tcp port 80 and host ubunlog.com'
tcpdump 'dst host 216.239.37.99 && port 80'
```
#### Limitowanie zbieranych danych 
```
tcpdump -c [number of packets]
tcpdump -i eth0 -c 5  # tylko 5 pakietow
tcpdump -i eth0 greater 1024 # Przechwytywanie pakietów o określonej wielkości
tcpdump -i eth0 less 128
```
#### Wyświetlanie danych
```
tcpdump -i eth0 -n      # -n (disable name resolution) wymusza wyswietlanie adresu ip zamiast nazwy dns -nn disable port resolution
tcpdump -i eth0 -ttttt  # -t(default) różnicę czasu pomiędzy kolejnymi pakietami -tt linux date -ttt liczyć czas od początku przechwytywania -ttttt obecny czas w formacie „dzień i godzina”
tcpdump -i eth0 -v # -vvv
tcpdump -i eth0 -A # wyświetlić treść komunikacji w formacie ASCII przydatne dla http icmp
tcpdump -i eth0 -x # w formacie HEX
tcpdump -i eth0 -X # w formacie HEX i ASCII
```
#### Zapisywanie danych
```
tcpdump -i [interface] -w [filename]
tcpdump -i eth0 -w /tmp/nagranie.pcap
tcpdump -i eth0 -s 64 -w /tmp/nagranie.pcap # możliwość jej późniejszej analizy np. w aplikacji [Wireshark](https://www.wireshark.org/)
tcpdump -i eth0 -s 64 -w /tmp/nagranie.pcap # Zapisywanie n pierwszych bajtów każdego z pakietów komunikacji do pliku
tcpdump -i eth0 -v -w /tmp/nagranie.pcap  # licznik w opcji verbose pozwala przerwac w odpowiednim momecie
tcpdump -i eth0 -c 5 -w /tmp/nagranie.pcap # okreslenie ile pakietow zapisac
tcpdump -r /tmp/nagranie.pcap # Wyświetlanie danych z pliku
tcpreplay -i eth0 /tmp/nagranie.pcap # dane są wysyłane przez wskazany interfejs sieciowy do sieci

```
kubectl -n istioinaction exec deploy/webapp -c istio-proxy \
-- sudo tcpdump -l --immediate-mode -vv -s 0 \
'(((ip[2:2] - ((ip[0]&0xf)<<2)) - ((tcp[12]&0xf0)>>2)) != 0)'
```