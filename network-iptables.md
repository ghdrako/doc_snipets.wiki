* https://iptables.pl/
* https://www.frozentux.net/iptables-tutorial/iptables-tutorial.html#STATEMACHINE
* https://medium.com/swlh/fix-a-random-network-connection-reset-issue-in-docker-kubernetes-5c57a11de170


To list all IPv4/IPv6 rules:
```
sudo iptables -S
sudo ip6tables -S
```
To list all tables rules:
```
sudo iptables -L -v -n | more
```
list all rules for INPUT tables:
```
sudo iptables -L INPUT -v -n
sudo iptables -S INPUT
```
Viewing all iptables rules in Linux
```
iptables -S
iptables --list
iptables -L
iptables -S TABLE_NAME
iptables --table NameHere --list
iptables -t NameHere -L -n -v --line-numbers
```
Print all rules in the selected chain
```
sudo iptables -S
sudo iptables -S INPUT
iptables -S OUTPUT

udo ip6tables -S
sudo ip6tables -S INPUT
ip6tables -S OUTPUT
```
List rules for given tables
```
iptables -L INPUT
iptables -L FORWARD
iptables -L OUTPUT
iptables -L
# Listing IPv6 rules #
ip6tables -L INPUT
ip6tables -L FORWARD
ip6tables -L OUTPUT
ip6tables -L
```




iptables is a user-space utility program that allows a system administrator to configure the IP packet filter rules of the Linux kernel firewall, implemented as different Netfilter modules. The filters are organized in different tables, which contain chains of rules for how to treat network traffic packets.

Każda z tabel służy do przetwarzania pakietów różnego rodzaju i zawiera kilka łańcuchów[[1]](https://pl.wikipedia.org/wiki/Iptables#cite_note-1):

    filter – domyślna tabela
        INPUT – pakiety przeznaczone dla lokalnego komputera
        FORWARD – pakiety routowane przez lokalny komputer
        OUTPUT – pakiety wygenerowane przez lokalny komputer
    nat – pakiety nawiązujące nowe połączenia
        PREROUTING – dla zmian w pakietach zanim zostaną routowane
        OUTPUT – dla zmian w lokalnie wygenerowanych pakietach zanim zostaną routowane
        POSTROUTING – dla zmian w pakietach tuż przed ich wysłaniem
    mangle – dla wyspecjalizowanych zmian w pakietach
        PREROUTING – dla zmian w pakietach przychodzących zanim zostaną routowane
        OUTPUT – dla zmian w lokalnie wygenerowanych pakietach, przed ich routowaniem
        INPUT – dla zmian w pakietach zmierzających do lokalnego komputera
        FORWARD – dla zmian w pakietach routowanych przez lokalny komputer
        POSTROUTING – dla zmian w pakietach po routingu, tuż przed ich wysłaniem
    raw – do tej tabeli pakiety trafiają najpierw – ma ona najwyższy priorytet
        PREROUTING – pakiety przychodzące przez jakikolwiek interfejs sieciowy
        OUTPUT – pakiety generowane przez lokalne procesy

Każdy z tych predefiniowanych łańcuchów posiada sposób postępowania względem pakietów, które do niego trafiają, np. DROP (odrzucenie pakietu). Administrator może w razie potrzeby tworzyć swoje własne łańcuchy. Reguły pozwalają na podjęcie określonych działań z uwzględnieniem rodzaju i przeznaczenia pakietu, np. [port](https://pl.wikipedia.org/wiki/Port_protoko%C5%82u), [host](https://pl.wikipedia.org/wiki/Host), wykorzystany [protokół](https://pl.wikipedia.org/wiki/Protok%C3%B3%C5%82_komunikacyjny), [czas życia](https://pl.wikipedia.org/wiki/Czas_%C5%BCycia_pakietu) (TTL) itp.

Gdy pakiet trafia do łańcucha wędruje przez znajdujące się w nim reguły dopóki nie trafi na taką, która skierowuje go do określonego celu. Niektóre z nich to ACCEPT (zaakceptowanie pakietu), DROP (odrzucenie) i REJECT (odrzucenie z powiadomieniem nadawcy).

```
 # iptables -P FORWARD DROP
 # iptables -P INPUT DROP
 # iptables -A INPUT --protocol tcp --destination-port 22 -j ACCEPT
 # iptables -A INPUT --protocol tcp --destination-port 80 -j ACCEPT
```

```
-A FILTERS -i eth0 -m state --state INVALID -m limit --limit 1/sec       -j LOG --log-prefix "invalid: " --log-level 7
-A FILTERS -i eth0 -m state --state INVALID -j DROP
...
...
# Allow artifactory
-A FILTERS -s 192.168.artifactory/32 -j ACCEPT
...
-A FILTERS -j REJECT
```

Dobrze jest dodac ``-A FILTERS -i eth0 -m state --state INVALID -j DROP`` przed ``-A FILTERS -s 192.168.artifactory/32 -j ACCEPT``