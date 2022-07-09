## General OpenSSL Commands
### Generating Public and Private Keys
#### Generating RSA 
```
ssh-keygen -t rsa -b 4096 
```
KeysGenerate 2048 bit RSA Private Key saved as KEY1.pem
```
openssl genrsa -out KEY1.pem 2048
```
Generate 4096 bit RSA Private Key, encrypted with AES128
```
openssl genrsa -out KEY2.pem -aes128 4096
```
* Key size must be last argument of command
* Omit -out <FILE> argument to output to StdOut
* Other encryption algorithms are also supported:
-aes128, -aes192, -aes256, -des3, -des

#### Generating DSA Keys:
Generate DSA Parameters File
```
openssl dsaparam -out DSA-PARAM.pem 1024
```
Generate DSA Keys file with Parameters file
```
openssl gendsa -out DSA-KEY.pem DSA-PARAM.pem
```
Generate DSA Parameters and Keys in one File
```
openssl dsaparam -genkey -out DSA-PARAM-KEY.pem 2048
```
See Inspecting section to view file contents.

#### Generating Elliptic Curve Keys:
```
ssh-keygen -t ecdsa-b 512 -m PEM
```
Generate EC Parameters file
```
openssl genpkey -genparam -algorithm EC -pkeyopt ec_paramgen_curve:secp384r1 -out EC-PARAM.pem
```
Generate EC Keys from Parameters file
```
openssl genpkey -paramfile EC-PARAM.pem -out EC-KEY.pem
```
Generate EC Keys directly
```
openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 -out EC-KEY.pem
```
View supported Elliptic Curves
```
openssl ecparam -list_curves
```
Recommended Curves: prime256v1, secp384r1, secp521r1


### Inspecting RSA, DSA, and Elliptic Curve Keys
#### Inspecting RSA Key Files
Converting an RSA Private Key into text
```
openssl rsa -in KEY.pem -noout -text
```
Removing encryption from an RSA key file
```
openssl rsa -in ENCRYPTED-KEY.pem -out KEY.pem
```
Encrypting an RSA Key File
```
openssl rsa -in KEY.pem -aes128 -out ENCRYPTED-KEY.pem
```
#### Inspecting DSA Parameters and Keys
Inspecting DSA Parameters file
```
openssl dsaparam -in DSA-PARAM.pem -text -noout
```
Inspecting DSA Private Key file
```
openssl dsa -in DSA-KEY.pem -text -noout
```

#### Inspecting EC Parameters and Keys
Inspecting Elliptic Curve (EC) Parameters file
```
openssl ecparam -in EC-PARAM.pem -text -noout
```
Inspecting Elliptic Curve (EC) Private Key file
```
openssl ec -in EC-KEY.pem -text -noout
```

#### Inspecting any Key file using pkey utility
Converting any Private Key file into text (RSA, DSA, or EC)
```
openssl pkey -in KEY.pem -noout -text
```
Extracting only Public Key as text from any Key file
```
openssl pkey -in KEY.pem -noout -text_pub
```
Extracting only Public Key in PEM format
```
openssl pkey -in KEY.pem -pubout
```
``pkey`` expects a Private Key file. Public Key file can be read with ``-pubin``
#### Check if RSA Key matches a CSR or Cert
Compare Modulus values to see if files match each other
```
openssl req -in CSR.pem -noout -modulus
openssl x509 -in CERT.pem -noout -modulus
openssl rsa -in KEY.pem -noout -modulus
```
#### Check if EC Key matches a CSR or Cert
Compare Public Key values to see if files match each other
```
openssl req -in EC-CSR.pem -noout -pubkey
openssl x509 -in EC-CERT.pem -noout -pubkey
openssl ec -in EC-KEY.pem -pubout
```


### Generating Certificate Signing Requests (CSRs) and Self-Signed Certificates

#### Generating CSRs:
Generate CSR with existing Private Key file
```
openssl req -new -key KEY.pem -out CSR.pem
```
Generate CSR and new Private Key file
```
openssl req -new -newkey <alg:opt> -nodes -out CSR.pem
```

#### Generating Self-Signed Certificates
Generate Certificate with existing Private Key file
```
openssl req -x509 -key KEY.pem -out CERT.pem
```
Generate Certificate and new Private Key file
```
openssl req -x509 -newkey <alg:opt> -nodes -out CERT.pem
```






Generate a new private key and Certificate Signing Request
```
openssl req -out CSR.csr -new -newkey rsa:2048 -nodes -keyout privateKey.key
```
Auto Generate a new private key and Certificate Signing Request
https://mediatemple.net/community/products/dv/360038646712/generating-a-san-ssl-csr
```
app.cnf:

[ req ]
default_bits = 2048
distinguished_name = req_distinguished_name
req_extensions = req_ext
[ req_distinguished_name ]
countryName = Country Name (2 letter code)
stateOrProvinceName = State or Province Name (full name)
localityName = Locality Name (eg, city)
organizationName = Organization Name (eg, company)
organizationalUnitName = Organization Unit Name (eg, company unit)
commonName = Common Name (e.g. server FQDN or YOUR name)
emailAddress = E-mail address
[ req_ext ]
subjectAltName = @alt_names
[alt_names]
```

```
 openssl req -new -newkey rsa:2048 -nodes -keyout app.key -out app.csr -config app.cnf
```

Generate a self-signed certificate (see How to Create and Install an Apache Self Signed Certificate for more info)
```
openssl req -x509 -sha256 -nodes -days 365 -newkey rsa:2048 -keyout privateKey.key -out certificate.crt
```
Generate a certificate signing request (CSR) for an existing private key
```
openssl req -out CSR.csr -key privateKey.key -new
```
Generate a certificate signing request based on an existing certificate
```
openssl x509 -x509toreq -in certificate.crt -out CSR.csr -signkey privateKey.key
```
Remove a passphrase from a private key
```
openssl rsa -in privateKey.pem -out newPrivateKey.pem
```
#### Example
san.cf:
```
[ req ]
default_bits       = 2048
distinguished_name = req_distinguished_name
req_extensions     = v3_req

[req_distinguished_name]
countryName = Country Name (2 letter code)
countryName_default = US
stateOrProvinceName = State or Province Name (full name)
stateOrProvinceName_default = OR
localityName = Locality Name (eg, city)
localityName_default = Portland
organizationalUnitName	= Organizational Unit Name (eg, section)
organizationalUnitName_default	= example
commonName = example.org
commonName_max	= 64

[ v3_req ]
# Extensions to add to a certificate request
basicConstraints = CA:FALSE
subjectAltName = @alt_names

[alt_names]
DNS.1   = private-registry.localdomain
DNS.2   = localhost.localdomain
DNS.3   = localhost
IP.1    = 127.0.0.1
```
```
openssl req -out sslcert.csr -newkey rsa:2048 -nodes -keyout domain.key -config san.cnf
openssl req -noout -text -in sslcert.csr | grep DNS
openssl x509 -signkey domain.key -in sslcert.csr -req -days 3650 -out domain.crt
```


# Checking Using OpenSSL

Check a Certificate Signing Request (CSR)
```
openssl req -text -noout -verify -in CSR.csr
```
Check a private key
```
openssl rsa -in privateKey.key -check
```
Check a certificate
```
openssl x509 -in certificate.crt -text -noout
openssl x509 -in certificate.pem -text
```
Check a PKCS#12 file (.pfx or .p12)
```
openssl pkcs12 -info -in keyStore.p12
```
## Converting Using OpenSSL

Convert a DER file (.crt .cer .der) to PEM
```
openssl x509 -inform der -in certificate.cer -out certificate.pem
```
Convert a PEM file to DER
```
openssl x509 -outform der -in certificate.pem -out certificate.der
```
Convert a PKCS#12 file (.pfx .p12) containing a private key and certificates to PEM
```
openssl pkcs12 -in keyStore.pfx -out keyStore.pem -nodes
```
You can add -nocerts to only output the private key or add -nokeys to only output the certificates.
Convert a PEM certificate file and a private key to PKCS#12 (.pfx .p12)
```
openssl pkcs12 -export -out certificate.pfx -inkey privateKey.key -in certificate.crt -certfile CACert.crt
```
Convert a PEM certificate file and a private key to PKCS#12 (.pfx .p12) with alias 
```
openssl pkcs12 -export -in mykeycertificate.pem.txt -out mykeystore.pkcs12 -name myAlias -noiter -nomaciter
```
The generated KeyStore is mykeystore.pkcs12 with an entry specified by the myAlias alias. This entry contains the private key and the certificate provided by the -in argument. The noiter and nomaciter options must be specified to allow the generated KeyStore to be recognized properly by JSSE.


check Diffie-Hellman primes via: 
```
openssl dhparam -in dhparams.pem -text -noout
```

dhparams.pem can be generated by 
```
openssl dhparam -out dhparams.pem 2048
openssl dhparam -dsaparam -out dhparam.pem 4096
```

### Debugging Using OpenSSL
* https://www.sslshopper.com/ssl-checker.html verify that an SSL certificate is installed correctly,
* https://www.sslshopper.com/csr-decoder.html verify CSR
* https://www.sslshopper.com/ssl-converter.html converter


Check an MD5 hash of the public key to ensure that it matches with what is in a CSR or private key
```
openssl x509 -noout -modulus -in certificate.crt | openssl md5
openssl rsa -noout -modulus -in privateKey.key | openssl md5
openssl req -noout -modulus -in CSR.csr | openssl md5
```
Check an SSL connection. All the certificates (including Intermediates) should be displayed
```
openssl s_client -connect www.paypal.com:443
```
