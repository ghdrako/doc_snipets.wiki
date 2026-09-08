# NIC queue length
ethtool -g ens2f1
 
# dropy na karcie
ethtool -S ens1f1 |grep drop
 
# budget  - ilość przerwanych pętli
cat /proc/net/softnet_stat  | awk '{print $3}'
 
/proc/sys/net/core/netdev_budget - ile framów ściągamy na raz(one
NAPI interrupt) z bufora karty zanim ksoftirqd odetnie dostęp do CPU,
limit dla wszystkich NIC
 
/proc/sys/net/core/dev_weight - ile framów ściągamy na raz(one NAPI
interrupt) z bufora karty, limit per CPU
 
# backlog
cat /proc/net/softnet_stat  | awk '{print $2}'
 
# sockety
netstat -s -u
LUB
cat /proc/net/snmp |grep Udp |column -t
LUB
netstat -i
 
# receive socket buffer size in bytes
/proc/sys/net/core/rmem_max
/proc/sys/net/core/rmem_default