base64 cert.pem -w 0 > cert.pem.b64


base64 --decode cert.pem.b64 > cert.pem
base64 -d cert.pem.b64 > cert.pem