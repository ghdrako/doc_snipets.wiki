```
export VAULT_CERT=/opt/vault/TLS/ca.pem
export VAULT_ADDR='https://<ip>:8200
export PATH=$PATH:/usr/local/bin
```
```
vault login -method=userpass username=<user>
vault kv list sectets/<path>
vault write /secrets/<path> <key1>=<value1> 
                            <key2>=<value2>
```

