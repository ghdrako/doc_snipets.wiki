```
-Djava.net.debug=SSL,handshake
```

Java 8,9,10 didn't implement TLS1.3 at all

Java 11,12
* keytool ciphers by default with DSA for backwards compatibility, unless -keyalg is provided
* Since Java 11, TLS1.3 is the new default encryption scheme for SSL sockets in JSSE, when it can be negotiated.
* DSA is not supported anymore in TLS1.3

It is therefore recommended to always generate certificates with explicit -keyalg RSA (or any other supported TLS1.3 algorithm) to avoid surprises.


RSA is the keytool's new default algorithm in OpenJDK 14