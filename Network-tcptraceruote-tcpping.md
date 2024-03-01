utilities:

* http://www.vdberg.org/~richard/tcpping.html

* http://michael.toren.net/code/tcptraceroute/

tcpping requires tcptracerout

By sending out TCP SYN packets instead of UDP or ICMP ECHO packets, tcptraceroute is able to bypass the most common firewall filters.

So, tcptraceroute does not measure the time it takes to complete the three-way handshake because that never happens. It measures the time from the initial SYN to the SYN/ACK. This is sometimes referred to as a half-open connection scan