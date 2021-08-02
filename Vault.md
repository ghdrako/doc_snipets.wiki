```
export VAULT_CERT=/opt/vault/TLS/ca.pem
export VAULT_ADDR='https://<ip>:8200
export PATH=$PATH:/usr/local/bin
```
```
vault login -method=userpass username=<user>
```
```
# add secrets from command line
vault write /secrets/<path> <key1>=<value1> 
                            <key2>=<value2>

# add secrets from json file:
Vault kv put  <path to secret> @plik.json

cat data.json
{
"key1":"value1",
"key2":"value2"
}

$ echo $MY_TOKEN | vault write consul/config/access token=-
```
```
vault kv list sectets/<path>
vault read /secrets/<path>
vault kv get <path to secret> 
```
```
# need admin rights
vault read auth/ldap/groups/test_acp_ad

vault read auth/token/lookup-self -field=policies

```
```
https://<ivault ip or url>:8200  logowanie ldap
```
